class ContextStore:

    def __init__(self):

        self.store = {}

    def save(self, scope, context_id, version, payload):

        key = f"{scope}:{context_id}"

        existing = self.store.get(key)

        if existing:

            if version <= existing["version"]:
                return False

        self.store[key] = {

            "version": version,

            "payload": payload

        }

        return True

    def get(self, scope, context_id):

        key = f"{scope}:{context_id}"

        return self.store.get(key)

    def all(self):

        return self.store


context_store = ContextStore()