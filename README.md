# 11주차 실습: Singleton 패턴 (Python)

## 실행 환경
- 언어: Python
- 버전: Python 3.12.10
- OS: Windows 11

## 파일 구성
- `singleton.py` : 싱글톤 클래스 `AppConfig`
- `main.py` : 실행해서 확인하는 코드 (같은 인스턴스인지, 상태 공유되는지, 직접 생성 막히는지)

## 실행 방법
```
python main.py
```

## 실행 결과
```
=== 동일 인스턴스 확인 ===
id(a) = 2132270856480
id(b) = 2132270856480
a is b -> True

=== 상태 공유 확인 ===
변경 전 b.counter = 0, b.mode = default
a.counter += 5, a.mode = 'dark'
변경 후 b.counter = 5, b.mode = dark

=== 직접 생성 차단 확인 ===
차단됨: AppConfig()로 직접 생성할 수 없음. get_instance() 사용
```
id 값은 실행할 때마다 바뀌는데 한 번 실행할 때 a, b는 같은 값이 나옴.

## 설명
인스턴스는 클래스 변수 `_instance`에 저장했다. `get_instance()`는 `_instance`가 None일 때, 즉 처음 호출할 때만 객체를 만들고 그 다음부터는 저장해둔 걸 그대로 돌려줘서 새 객체가 생기지 않는다. `AppConfig()`로 직접 만들려고 하면 에러가 나게 막아놨다. 실행해보면 `a is b`가 True로 나오는데 `is`는 값이 아니라 같은 객체인지 비교하는 거라 a와 b가 같은 인스턴스라는 걸 알 수 있다. 또 a로 counter랑 mode를 바꿨는데 b로 읽어도 바뀐 값이 나와서 상태도 공유되는 걸 확인했다.
