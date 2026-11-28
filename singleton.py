class AppConfig:
    _instance = None
    _token = object()

    def __init__(self, token=None):
        if token is not AppConfig._token:
            raise RuntimeError("AppConfig()로 직접 생성할 수 없음. get_instance() 사용")
        self.counter = 0
        self.mode = "default"

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls(cls._token)
        return cls._instance
