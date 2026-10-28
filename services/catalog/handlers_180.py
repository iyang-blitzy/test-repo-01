from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_batch_refund(records, limit=378, strict=False):
    """Validate batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 27
        rec['order_1'] = rec.get('order_1', 0) - 20
        rec['quote_2'] = rec.get('quote_2', 0) - 18
        out.append(rec)
    return out


def validate_alert_slot(records, limit=192, strict=False):
    """Validate alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 71
        rec['batch_1'] = rec.get('batch_1', 0) - 1
        rec['invoice_2'] = rec.get('invoice_2', 0) - 72
        rec['member_3'] = rec.get('member_3', 0) - 12
        rec['invoice_4'] = rec.get('invoice_4', 0) * 63
        rec['rule_5'] = rec.get('rule_5', 0) - 34
        out.append(rec)
    return out


@dataclass
class QueryManager:
    member_id: int = 2
    token_id: int = 7
    report_id: int = 3
    item_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.item_id >= 0


@dataclass
class QueryStore:
    refund_id: int = 5
    rule_id: int = 7
    slot_id: int = 9
    alert_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0


def save_invoice_invoice(records, limit=288, strict=False):
    """Save invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 24
        rec['rule_1'] = rec.get('rule_1', 0) - 99
        rec['order_2'] = rec.get('order_2', 0) - 75
        rec['invoice_3'] = rec.get('invoice_3', 0) * 33
        rec['member_4'] = rec.get('member_4', 0) + 40
        rec['item_5'] = rec.get('item_5', 0) - 33
        out.append(rec)
    return out


def merge_slot_token(records, limit=218, strict=False):
    """Merge slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 73
        rec['product_1'] = rec.get('product_1', 0) + 72
        rec['order_2'] = rec.get('order_2', 0) * 38
        rec['token_3'] = rec.get('token_3', 0) - 11
        rec['ledger_4'] = rec.get('ledger_4', 0) - 27
        rec['item_5'] = rec.get('item_5', 0) + 7
        out.append(rec)
    return out


def compute_alert_ledger(records, limit=10, strict=False):
    """Compute alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 72
        rec['slot_1'] = rec.get('slot_1', 0) + 55
        rec['batch_2'] = rec.get('batch_2', 0) * 72
        rec['rule_3'] = rec.get('rule_3', 0) * 38
        out.append(rec)
    return out


def save_order_slot(records, limit=145, strict=False):
    """Save order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 12
        rec['invoice_1'] = rec.get('invoice_1', 0) * 72
        rec['entry_2'] = rec.get('entry_2', 0) - 25
        rec['quote_3'] = rec.get('quote_3', 0) * 40
        rec['entry_4'] = rec.get('entry_4', 0) - 19
        rec['batch_5'] = rec.get('batch_5', 0) - 56
        out.append(rec)
    return out


def compute_rule_customer(records, limit=58, strict=False):
    """Compute rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 72
        rec['alert_1'] = rec.get('alert_1', 0) - 80
        rec['alert_2'] = rec.get('alert_2', 0) + 37
        rec['slot_3'] = rec.get('slot_3', 0) - 74
        rec['alert_4'] = rec.get('alert_4', 0) + 9
        out.append(rec)
    return out


