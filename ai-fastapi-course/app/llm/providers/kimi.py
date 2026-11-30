from app.core.config import settings
from app.llm.providers.openai_compatible import OpenAICompatibleProvider
from app.llm.schemas import LLMProviderName


class KimiProvider(OpenAICompatibleProvider):
    provider_name = LLMProviderName.KIMI

    def __init__(self):
        super().__init__(
            api_key=settings.kimi_api_key,
            base_url=settings.kimi_base_url,
            default_model="kimi-k2",
            timeout_seconds=60,
        )