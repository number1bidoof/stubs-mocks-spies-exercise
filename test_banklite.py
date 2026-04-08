from unittest.mock import *

from banklite import PaymentProcessor, Transaction


def setUp(self):
    self.gateway = MagicMock()
    self.audit = MagicMock()
    self.proc = PaymentProcessor(self.gateway, self.audit)

def make_txt(self, amount=100.00, tx_id="TX-001", user_id=1):
    return Transaction(tx_id=tx_id, user_id=user_id, amount=amount)
