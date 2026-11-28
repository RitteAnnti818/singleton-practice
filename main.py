from singleton import AppConfig

a = AppConfig.get_instance()
b = AppConfig.get_instance()

print("=== 동일 인스턴스 확인 ===")
print("id(a) =", id(a))
print("id(b) =", id(b))
print("a is b ->", a is b)

print("\n=== 상태 공유 확인 ===")
print(f"변경 전 b.counter = {b.counter}, b.mode = {b.mode}")
a.counter += 5
a.mode = "dark"
print("a.counter += 5, a.mode = 'dark'")
print(f"변경 후 b.counter = {b.counter}, b.mode = {b.mode}")

print("\n=== 직접 생성 차단 확인 ===")
try:
    AppConfig()
except RuntimeError as e:
    print("차단됨:", e)
