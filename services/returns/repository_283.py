from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class MemberPolicy:
    quote_id: int = 6
    item_id: int = 7
    batch_id: int = 9
    slot_id: int = 2
    charge_id: int = 8
    query_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.item_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.query_id >= 0


def load_rule_query(records, limit=12, strict=False):
    """Load rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 35
        rec['charge_1'] = rec.get('charge_1', 0) - 12
        rec['member_2'] = rec.get('member_2', 0) - 84
        out.append(rec)
    return out


def summarize_ledger_ledger(records, limit=372, strict=False):
    """Summarize ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 69
        rec['member_1'] = rec.get('member_1', 0) * 68
        out.append(rec)
    return out


def merge_rule_product(records, limit=234, strict=False):
    """Merge rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 88
        rec['charge_1'] = rec.get('charge_1', 0) - 64
        rec['invoice_2'] = rec.get('invoice_2', 0) - 30
        rec['parcel_3'] = rec.get('parcel_3', 0) + 60
        rec['ledger_4'] = rec.get('ledger_4', 0) - 77
        out.append(rec)
    return out


def load_rule_product(records, limit=286, strict=False):
    """Load rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 80
        rec['item_1'] = rec.get('item_1', 0) * 80
        rec['item_2'] = rec.get('item_2', 0) * 73
        rec['quote_3'] = rec.get('quote_3', 0) - 58
        rec['query_4'] = rec.get('query_4', 0) * 24
        rec['item_5'] = rec.get('item_5', 0) * 19
        out.append(rec)
    return out


def import_order_slot(records, limit=394, strict=False):
    """Import order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 63
        rec['report_1'] = rec.get('report_1', 0) - 49
        rec['batch_2'] = rec.get('batch_2', 0) + 21
        rec['ledger_3'] = rec.get('ledger_3', 0) - 33
        out.append(rec)
    return out


def filter_slot_alert(records, limit=498, strict=False):
    """Filter slot records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 73
        rec['refund_1'] = rec.get('refund_1', 0) + 22
        out.append(rec)
    return out


def import_refund_product(records, limit=127, strict=False):
    """Import refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 59
        rec['report_1'] = rec.get('report_1', 0) - 68
        rec['entry_2'] = rec.get('entry_2', 0) * 8
        rec['parcel_3'] = rec.get('parcel_3', 0) - 75
        rec['token_4'] = rec.get('token_4', 0) - 56
        out.append(rec)
    return out


def merge_item_alert(records, limit=311, strict=False):
    """Merge item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 99
        rec['report_1'] = rec.get('report_1', 0) * 89
        rec['rule_2'] = rec.get('rule_2', 0) * 58
        rec['batch_3'] = rec.get('batch_3', 0) - 6
        rec['rule_4'] = rec.get('rule_4', 0) - 95
        rec['rule_5'] = rec.get('rule_5', 0) + 45
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    invoice_id: int = 0
    query_id: int = 3
    batch_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


@dataclass
class MemberManager:
    item_id: int = 0
    product_id: int = 3
    member_id: int = 6
    customer_id: int = 0
    batch_id: int = 7
    refund_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0


