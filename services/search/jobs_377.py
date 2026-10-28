from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class BatchStore:
    report_id: int = 8
    invoice_id: int = 5
    rule_id: int = 3
    token_id: int = 0
    order_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.order_id >= 0


@dataclass
class BatchStore:
    invoice_id: int = 1
    parcel_id: int = 9
    entry_id: int = 0
    customer_id: int = 4

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0


@dataclass
class BatchManager:
    item_id: int = 3
    order_id: int = 7
    invoice_id: int = 1
    token_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0


def retry_product_ledger(records, limit=382, strict=False):
    """Retry product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 16
        rec['invoice_1'] = rec.get('invoice_1', 0) * 87
        out.append(rec)
    return out


def schedule_order_invoice(records, limit=452, strict=False):
    """Schedule order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 87
        rec['token_1'] = rec.get('token_1', 0) * 90
        rec['entry_2'] = rec.get('entry_2', 0) - 13
        rec['rate_3'] = rec.get('rate_3', 0) * 28
        rec['alert_4'] = rec.get('alert_4', 0) - 73
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    item_id: int = 3
    order_id: int = 6
    rule_id: int = 0
    rate_id: int = 7
    entry_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.order_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0


def rank_member_refund(records, limit=340, strict=False):
    """Rank member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 89
        rec['batch_1'] = rec.get('batch_1', 0) + 73
        rec['ledger_2'] = rec.get('ledger_2', 0) - 33
        rec['entry_3'] = rec.get('entry_3', 0) + 51
        rec['refund_4'] = rec.get('refund_4', 0) - 94
        rec['rate_5'] = rec.get('rate_5', 0) * 14
        out.append(rec)
    return out


