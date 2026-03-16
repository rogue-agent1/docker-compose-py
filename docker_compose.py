class ComposeParser:
    def __init__(s): s.services = {}
    def parse(s, text):
        current_service = None; current_key = None; indent_stack = []
        for line in text.split("\n"):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"): continue
            indent = len(line) - len(line.lstrip())
            if stripped == "services:": continue
            elif indent == 2 and stripped.endswith(":"):
                current_service = stripped[:-1]
                s.services[current_service] = {}; current_key = None
            elif indent == 4 and ":" in stripped:
                key, _, val = stripped.partition(":")
                val = val.strip()
                current_key = key.strip()
                if val: s.services[current_service][current_key] = val
                else: s.services[current_service][current_key] = []
            elif indent >= 6 and stripped.startswith("- "):
                val = stripped[2:]
                if isinstance(s.services[current_service].get(current_key), list):
                    s.services[current_service][current_key].append(val)
        return s.services
    def validate(s):
        errors = []
        for name, svc in s.services.items():
            if "image" not in svc and "build" not in svc:
                errors.append(f"{name}: needs image or build")
        return errors
    def summary(s):
        for name, svc in s.services.items():
            img = svc.get("image", svc.get("build", "custom"))
            ports = svc.get("ports", [])
            print(f"  {name}: {img}" + (f" ports={ports}" if ports else ""))
def demo():
    compose = """services:
  web:
    image: nginx:latest
    ports:
      - 80:80
      - 443:443
  db:
    image: postgres:15
    ports:
      - 5432:5432
  redis:
    image: redis:7
"""
    p = ComposeParser(); p.parse(compose)
    print("Services:"); p.summary()
    errors = p.validate()
    print(f"Validation: {'OK' if not errors else errors}")
if __name__ == "__main__": demo()\n