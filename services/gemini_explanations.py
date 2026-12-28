"""Google-hosted Gemini explanations with the shared reviewed-evidence boundary.

This is separate from the legacy services.gemini OpenAI compatibility wrapper.
No key pool, automatic billing activation, or production opt-in is implicit.
"""
import os
import re

from services.nvidia_explanations import (
    NvidiaExplanationProvider, _retry_after_header,
)


GEMINI_MODEL = 'gemini-3.1-flash-lite'
GEMINI_URL = 'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions'
OWNER_ACCEPTED_AUDIENCE = 'owner_accepted_mixed_audience'
AUDIENCES = frozenset({'adults_only', OWNER_ACCEPTED_AUDIENCE})


class GeminiExplanationProvider(NvidiaExplanationProvider):
    """Reuse transport deadlines, admission and grounding; pin Google's endpoint."""

    provider_name = 'gemini'
    explanation_model = GEMINI_MODEL
    # gemini-3.1-flash-lite intermittently answers 503 "high demand". Retry
    # the SAME model after a short pause: the released 1.0.3 app accepts only
    # gemini-3.1-flash-lite answers, so a different fallback model's reply was
    # always shown to learners as "No answer arrived".
    fallback_models = (GEMINI_MODEL,)
    busy_retry_delay = 1.5
    # App 1.0.4+ sends X-ILM-AI-Models: gemini-any and accepts any Gemini
    # model, so a busy primary can hand over to a different, less loaded one.
    # 2.5-flash spends tokens on thinking even at "minimal" and then stops
    # with finish_reason=length; "none" disables thinking for this model.
    open_fallback_models = ('gemini-2.5-flash',)
    model_overrides = {'gemini-2.5-flash': {'reasoning_effort': 'none'}}

    def __init__(self, keys, *, usage='authorized_hosted_application', **kwargs):
        # One string keeps the historical single-key behavior; a list is an
        # operator-reviewed credential pool rotated inside each request.
        if isinstance(keys, str):
            keys = [keys]
        keys = list(keys)
        if not keys or not all(isinstance(k, str) and k for k in keys):
            raise ValueError('at least one api key is required')
        super().__init__(keys[0], usage=usage, **kwargs)
        self._keys = tuple(keys)
        # Per-process key state; a restart simply starts every key healthy.
        self._key_states = [{'disabled': False, 'cooldown_until': 0.0}
                            for _ in keys]
        self._key_cursor = 0

    # Multi-key rotation. Per-key cooldowns replace the provider-wide pause:
    # one exhausted credential must not bench the whole pool, and a single
    # 5xx/timeout never cools a key down.
    def _key_attempt_limit(self):
        return min(3, len(self._keys))

    def _request_key(self, tried):
        now = self._clock()
        with self._lock:
            states = self._key_states
            ready = {i for i in range(len(states))
                     if i not in tried and not states[i]['disabled']
                     and states[i]['cooldown_until'] <= now}
            if ready:
                for offset in range(len(states)):
                    index = (self._key_cursor + offset) % len(states)
                    if index in ready:
                        self._key_cursor = (index + 1) % len(states)
                        return index
            cooling = [i for i in range(len(states))
                       if i not in tried and not states[i]['disabled']
                       and states[i]['cooldown_until'] > now]
            # With several credentials, probe the earliest-recovering one so a
            # full cooldown never becomes a hard outage. A lone cooling key
            # keeps its pause instead of being hammered on every request.
            if cooling and sum(not s['disabled'] for s in states) > 1:
                return min(cooling, key=lambda i: states[i]['cooldown_until'])
            return None

    def _key_http_result(self, index, status, retry):
        if len(self._keys) == 1:
            # Single-key configs (including the OpenAI adapter) keep the
            # original provider-wide pause/disable semantics exactly.
            return super()._key_http_result(index, status, retry)
        if status == 402:
            # Billing-level refusal stays provider-wide, as before.
            with self._lock:
                self._quota_exhausted = True
            return
        cooldown = 0.0
        if status == 429:
            cooldown = self._key_cooldown_seconds()
            if retry:
                cooldown = max(cooldown, _retry_after_header(retry))
        disable = status in (401, 403)
        if not cooldown and not disable:
            return  # 5xx and other statuses never cool a key down
        with self._lock:
            state = self._key_states[index]
            if disable:
                state['disabled'] = True
            else:
                state['cooldown_until'] = max(
                    state['cooldown_until'], self._clock() + cooldown)

    def _key_rotate(self, index, status):
        if len(self._keys) == 1:
            return super()._key_rotate(index, status)
        if status in (401, 403, 429):
            return True
        if isinstance(status, int) and 500 <= status <= 599:
            return True
        return status in ('timeout', 'connection')

    def _key_success(self, index):
        # A working credential is healthy again even inside its cooldown.
        with self._lock:
            self._key_states[index]['cooldown_until'] = 0.0

    @staticmethod
    def _key_cooldown_seconds():
        try:
            return max(1, int(os.environ.get('GEMINI_KEY_COOLDOWN_SECONDS', '3600')))
        except (TypeError, ValueError):
            return 3600

    def fallback_models_for(self, context):
        if context.get('any_gemini_model') is True:
            return self.open_fallback_models
        return self.fallback_models
    explanation_url = GEMINI_URL
    capabilities = frozenset({'reviewed-text-v2'})
    read_timeout_seconds = 12
    system_suffix = (
        " JSON talabi: quotes[].text dagi HAR BIR iqtibos aynan o'sha paragrafning "
        "text satrida ham so'zma-so'z, tinish belgilari va harf kattaligigacha "
        "bir xil bo'lishi SHART. Faqat mazmunini qayta aytish yetarli emas. "
        "Avval qisqa izoh, so'ng text ichida aynan iqtibosni yozing. "
        "quotes alohida ro'yxati text ichidagi iqtibosning o'rnini bosmaydi. "
        "Javobni yuborishdan avval har bir quotes[].text text ichida borligini tekshiring. "
        "EXCEPTION: subject-chat allows {{quote:0}} placeholders explicitly. "
        "For subject-chat prefer those placeholders instead of duplicating quote text."
    )
    # Gemini 3.1 does not support reasoning_effort=none. No tools/search enabled.
    request_options = dict(reasoning_effort='minimal', max_tokens=2000,
                           stream=False, response_format={'type': 'json_object'})

    def chat(self, context):
        # The same instance owns admission, quota and circuit state for chat
        # and explanations. Chat is never a second budget or a key pool.
        return self.explain(dict(context, mode='subject_chat'))

    def generation_options(self, context):
        if context.get('mode') == 'certificate':
            # A certificate answer is a calculation. Live trial 2026-12-14:
            # "low" fudged algebra to reach the key, "high" spent ~7.7k thinking
            # tokens and stopped on length; "medium" solved in 6-8 s.
            return dict(self.request_options, reasoning_effort='medium', max_tokens=12000)
        if context.get('mode') == 'subject_chat':
            # Short conversational turns leave time for a bounded format repair.
            # Truncated output still fails closed; no deadline is extended.
            # AI_CHAT_MAX_TOKENS caps the per-turn output budget (default 1200).
            try:
                chat_tokens = int(os.environ.get('AI_CHAT_MAX_TOKENS', '1200'))
            except (TypeError, ValueError):
                chat_tokens = 1200
            return dict(self.request_options, max_tokens=max(256, chat_tokens))
        return super().generation_options(context)

    def slots_for(self, context):
        if context.get('mode') == 'certificate':
            # Slow solving turns must not fill the chat's two slots.
            with self._lock:
                if not hasattr(self, '_certificate_slots'):
                    import threading
                    self._certificate_slots = threading.BoundedSemaphore(2)
            return self._certificate_slots
        return super().slots_for(context)

    # The app waits 60 s for an answer. Gemini sometimes needs 10-15 s, so the
    # old 16 s budget (8 s for the first try) showed learners "try again" on
    # answers that were only slow. Two tries of up to 16 s each now fit.
    CHAT_DEADLINE_SECONDS = 34
    CHAT_READ_TIMEOUT_SECONDS = 16

    def deadline_seconds(self, context):
        return 55 if context.get('mode') == 'certificate' else self.CHAT_DEADLINE_SECONDS

    def read_timeout_for(self, context):
        return 45 if context.get('mode') == 'certificate' else self.CHAT_READ_TIMEOUT_SECONDS

    # Milliy sertifikat solutions (services.certificate_tutor): the question,
    # its figure and the checked key come from the server bank, not the client.
    def system_message(self, context):
        if context.get('mode') == 'certificate':
            from services.certificate_tutor import system_prompt
            return system_prompt(context)
        return super().system_message(context)

    def user_content(self, body, context):
        if context.get('mode') == 'certificate':
            from services.certificate_tutor import user_content
            return user_content(body, context)
        return super().user_content(body, context)

    def prepare_payload(self, context):
        if context.get('mode') == 'certificate':
            return context['body']
        if context.get('mode') == 'subject_chat':
            from services.subject_tutor import provider_payload
            return provider_payload(context)
        return super().prepare_payload(context)

    def system_prompt(self, context):
        if context.get('mode') == 'subject_chat':
            from services.subject_tutor import SYSTEM_PROMPT
            return SYSTEM_PROMPT + (
                '\nPrefer explicit {{quote:0}} slots. Each evidence includes exact '
                'quote_options. Prefer quotes:[{"evidence_id":"e1","quote_id":"q1"}] '
                'using an option from that SAME evidence instead of copying text. '
                'The server resolves only known options and validates the entire answer. '
                'Do not repeat the selected quote after its slot. If no option fits, '
                'the original exact quotes[].text format remains available.'
            )
        return super().system_prompt(context)

    def validate_content(self, raw, context):
        if context.get('mode') == 'certificate':
            from services.certificate_tutor import validate
            return validate(raw, context)
        if context.get('mode') == 'subject_chat':
            from services.subject_tutor import validate_reply
            return validate_reply(raw, context)
        return super().validate_content(raw, context)

    def format_retry_instruction(self, raw, context):
        if context.get('mode') == 'certificate':
            from services.certificate_tutor import retry_instruction
            return retry_instruction(context)
        if context.get('mode') == 'subject_chat':
            from services.subject_tutor import grounding_reason
            reason = grounding_reason(raw, context)
            if reason in {'quote_typography', 'quote_not_in_source', 'quote_not_in_paragraph'}:
                return (
                    '\nQUOTE CORRECTION: Generate a fresh answer. For each paragraph, '
                    'use a real evidence_id and a quote_id from that same evidence '
                    'item’s quote_options. Return only those two keys in each quote '
                    'object. Include the matching {{quote:0}} placeholder in '
                    'paragraph.text and let the server insert the exact source text. '
                    'All evidence and numeric validation still applies.'
                )
            if reason == 'unsupported_numbers' and context.get('subject') == 'matematika':
                return (
                    '\nGROUNDING CORRECTION: A number in your answer is neither in its '
                    'cited evidence nor in a checked equality. Generate a fresh answer. '
                    'Write every calculation as one complete, true equality inside '
                    '$...$ with plain numbers and + - * / ^ ( ), for example '
                    '$720 = 2 * 360$. Every new number must appear in such an '
                    'equality. Do not state a result in words only. All other '
                    'validation still applies.'
                )
            if reason == 'unsupported_numbers':
                return (
                    '\nGROUNDING CORRECTION: Your answer contained a number absent '
                    'from its cited evidence. Generate a fresh answer using only '
                    'facts and quantities in the cited evidence. Do not number '
                    'paragraphs or invent numeric examples. Do not merely remove '
                    'digits from an unsupported claim. All validation still applies.'
                )
        return None

    def content_fields(self, content, context):
        if 'essay' in context:  # services.certificate_essay: scores and paragraphs
            return dict(content, language='uz', grounding='rubric_and_quotes_checked')
        if context.get('mode') == 'certificate':
            return dict(language='uz', grounding='checked_key_not_semantic_verification',
                        paragraphs=content)
        if context.get('mode') == 'subject_chat':
            return dict(language='uz', status=content['status'],
                        grounding='citations_and_quotes_checked_not_semantic_verification',
                        paragraphs=content['paragraphs'])
        return super().content_fields(content, context)


def _config_api_keys(data, base_fields):
    """Exactly one of api_key or api_keys is allowed; never both."""
    # Both standard and authorization keys exist. Syntax is not proof
    # of validity, free-tier eligibility or audience authorization.
    pattern = r'(?:AIza|AQ\.)[A-Za-z0-9_.-]{16,500}'
    fields = set(data)
    if fields == base_fields | {'api_key'}:
        value = data.get('api_key')
        if isinstance(value, str) and re.fullmatch(pattern, value):
            return [value]
    elif fields == base_fields | {'api_keys'}:
        value = data.get('api_keys')
        if (isinstance(value, list) and 1 <= len(value) <= 8
                and all(isinstance(k, str) and re.fullmatch(pattern, k)
                        for k in value)
                and len(set(value)) == len(value)):
            return list(value)
    raise ValueError('invalid_private_explanation_config')


def from_reviewed_config(data):
    usage = data.get('usage')
    review_field = ('trial_review_reference' if usage == 'internal_evaluation'
                    else 'hosted_use_review_reference')
    base_fields = {'provider', 'model', 'usage', 'audience', 'free_only',
                   review_field, 'audience_review_reference',
                   'data_processing_review_reference', 'free_plan_review_reference'}
    keys = _config_api_keys(data, base_fields)
    if (data.get('provider') != 'gemini_explanation'
            or data.get('model') != GEMINI_MODEL
            or usage not in {'internal_evaluation', 'authorized_hosted_application'}
            or data.get('audience') not in AUDIENCES or data.get('free_only') is not True):
        raise ValueError('invalid_private_explanation_config')
    if usage == 'internal_evaluation':
        from services.nvidia_study_help import trial_allowed
        if not trial_allowed():
            raise ValueError('internal_explanation_evaluation_only')
    for name in base_fields:
        if name.endswith('_reference') and (
                not isinstance(data[name], str) or not data[name].strip()
                or len(data[name]) > 500):
            raise ValueError('invalid_private_explanation_config')
    provider = GeminiExplanationProvider(keys, usage=usage)
    if data['audience'] == OWNER_ACCEPTED_AUDIENCE:
        if usage != 'authorized_hosted_application':
            raise ValueError('invalid_private_explanation_config')
        # The owner explicitly accepted Google's audience terms risk for the
        # school app (2026-11-25). Any learner with a recorded age may use the
        # source-bound tutor; grounding, subject scope and quotas are unchanged.
        provider.minimum_age = 1
        provider.owner_accepted_mixed_audience = True
    return provider
