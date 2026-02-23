from types import SimpleNamespace
import lesson_01.compare_llm_models as mod


def test_main_no_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    # Prevent loading .env from disk during this test
    monkeypatch.setattr(mod, "load_dotenv", lambda override=False: None)
    res = mod.main()
    assert res is None


def test_main_with_key_and_fake_client(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "testkey")

    class FakeResponses:
        def create(self, model, input):
            return SimpleNamespace(
                output=[SimpleNamespace(content=[SimpleNamespace(text="4")])]
            )

    class FakeClient:
        def __init__(self):
            self.responses = FakeResponses()

    monkeypatch.setattr(mod, "make_client", lambda: FakeClient())
    res = mod.main()
    assert res == "4"
