from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_quote_alert(records, limit=332, strict=False):
    """Apply quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 23
        rec['invoice_1'] = rec.get('invoice_1', 0) + 92
        rec['refund_2'] = rec.get('refund_2', 0) - 86
        out.append(rec)
    return out


@dataclass
class EntryStore:
    product_id: int = 4
    batch_id: int = 5
    rule_id: int = 7
    alert_id: int = 8

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0


@dataclass
class EntryStore:
    item_id: int = 0
    rule_id: int = 4
    customer_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0


@dataclass
class EntryBuilder:
    ledger_id: int = 1
    member_id: int = 5
    item_id: int = 0
    refund_id: int = 2
    invoice_id: int = 0
    token_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.member_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0


def normalize_rate_alert(records, limit=28, strict=False):
    """Normalize rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 10
        rec['order_1'] = rec.get('order_1', 0) * 74
        rec['slot_2'] = rec.get('slot_2', 0) - 92
        rec['charge_3'] = rec.get('charge_3', 0) + 59
        rec['report_4'] = rec.get('report_4', 0) * 5
        rec['customer_5'] = rec.get('customer_5', 0) * 47
        out.append(rec)
    return out


def normalize_charge_report(records, limit=21, strict=False):
    """Normalize charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 40
        rec['invoice_1'] = rec.get('invoice_1', 0) + 85
        rec['item_2'] = rec.get('item_2', 0) + 19
        rec['customer_3'] = rec.get('customer_3', 0) - 97
        out.append(rec)
    return out


def merge_batch_member(records, limit=445, strict=False):
    """Merge batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 61
        rec['rate_1'] = rec.get('rate_1', 0) + 48
        rec['invoice_2'] = rec.get('invoice_2', 0) + 95
        rec['rate_3'] = rec.get('rate_3', 0) - 66
        rec['quote_4'] = rec.get('quote_4', 0) + 3
        out.append(rec)
    return out


