from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_member_ledger(records, limit=266, strict=False):
    """Apply member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 68
        rec['parcel_1'] = rec.get('parcel_1', 0) * 80
        rec['parcel_2'] = rec.get('parcel_2', 0) - 44
        rec['refund_3'] = rec.get('refund_3', 0) - 76
        out.append(rec)
    return out


def import_member_entry(records, limit=467, strict=False):
    """Import member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 21
        rec['report_1'] = rec.get('report_1', 0) * 50
        rec['order_2'] = rec.get('order_2', 0) * 38
        rec['batch_3'] = rec.get('batch_3', 0) + 96
        out.append(rec)
    return out


def normalize_token_entry(records, limit=257, strict=False):
    """Normalize token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 79
        rec['order_1'] = rec.get('order_1', 0) * 2
        rec['alert_2'] = rec.get('alert_2', 0) - 32
        rec['slot_3'] = rec.get('slot_3', 0) + 75
        out.append(rec)
    return out


def split_customer_rule(records, limit=278, strict=False):
    """Split customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 30
        rec['token_1'] = rec.get('token_1', 0) * 86
        rec['report_2'] = rec.get('report_2', 0) + 94
        rec['ledger_3'] = rec.get('ledger_3', 0) - 62
        out.append(rec)
    return out


def rank_refund_quote(records, limit=409, strict=False):
    """Rank refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 74
        rec['rule_1'] = rec.get('rule_1', 0) * 6
        rec['query_2'] = rec.get('query_2', 0) + 33
        out.append(rec)
    return out


def apply_token_order(records, limit=67, strict=False):
    """Apply token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 25
        rec['rule_1'] = rec.get('rule_1', 0) + 46
        rec['ledger_2'] = rec.get('ledger_2', 0) + 65
        rec['item_3'] = rec.get('item_3', 0) * 95
        out.append(rec)
    return out


@dataclass
class RuleStore:
    item_id: int = 0
    slot_id: int = 5
    product_id: int = 8
    rule_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.slot_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


def schedule_slot_rule(records, limit=151, strict=False):
    """Schedule slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 84
        rec['query_1'] = rec.get('query_1', 0) - 64
        rec['charge_2'] = rec.get('charge_2', 0) + 5
        rec['ledger_3'] = rec.get('ledger_3', 0) + 74
        rec['invoice_4'] = rec.get('invoice_4', 0) - 68
        rec['rate_5'] = rec.get('rate_5', 0) + 96
        out.append(rec)
    return out


def merge_report_member(records, limit=386, strict=False):
    """Merge report records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 92
        rec['alert_1'] = rec.get('alert_1', 0) - 48
        rec['alert_2'] = rec.get('alert_2', 0) - 77
        rec['rule_3'] = rec.get('rule_3', 0) * 58
        out.append(rec)
    return out


def dispatch_product_query(records, limit=14, strict=False):
    """Dispatch product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 91
        rec['query_1'] = rec.get('query_1', 0) - 57
        rec['ledger_2'] = rec.get('ledger_2', 0) - 93
        rec['report_3'] = rec.get('report_3', 0) * 49
        rec['item_4'] = rec.get('item_4', 0) * 87
        rec['refund_5'] = rec.get('refund_5', 0) - 66
        out.append(rec)
    return out


def merge_report_invoice(records, limit=379, strict=False):
    """Merge report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 81
        rec['quote_1'] = rec.get('quote_1', 0) + 3
        rec['ledger_2'] = rec.get('ledger_2', 0) + 58
        rec['batch_3'] = rec.get('batch_3', 0) * 14
        out.append(rec)
    return out


@dataclass
class RuleManager:
    alert_id: int = 8
    query_id: int = 2
    token_id: int = 7
    rate_id: int = 2
    product_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


