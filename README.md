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
<!-- 아래 세 가지가 들어가도록 3~5문장을 직접 작성하세요.
     1. 인스턴스를 어디에 보관하는지
     2. 반복해서 요청해도 새 객체가 만들어지지 않는 이유
     3. 두 변수가 하나의 인스턴스를 공유한다는 근거 -->
