"""Application assembly: mount every domain router."""
import importlib

DOMAINS = ['accounts', 'addresses', 'adjustments', 'apitokens', 'audits', 'batches', 'billing', 'carriers', 'catalog', 'contracts', 'couriers', 'devices', 'documents', 'employees', 'integrations', 'inventory', 'invoices', 'ledgers', 'locations', 'members', 'notifications', 'orders', 'payments', 'payroll', 'pricing', 'products', 'purchaseorders', 'referrals', 'refunds', 'shipments', 'suppliers', 'tasks', 'tickets', 'warehouses', 'webhooks', 'zones']


class _Router:
    def __init__(self):
        self.routes = []

    def get(self, path):
        def deco(fn):
            self.routes.append(("GET", path, fn))
            return fn
        return deco

    def post(self, path):
        def deco(fn):
            self.routes.append(("POST", path, fn))
            return fn
        return deco

    def patch(self, path):
        def deco(fn):
            self.routes.append(("PATCH", path, fn))
            return fn
        return deco


def build(auth):
    router = _Router()
    for dom in DOMAINS:
        mod = importlib.import_module("stocklattice.%s.routes" % dom)
        mod.register(router, auth)
    return router
