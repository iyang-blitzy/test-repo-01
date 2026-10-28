from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_item_rule(records, limit=21, strict=False):
    """Split item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 83
        rec['report_1'] = rec.get('report_1', 0) - 97
        rec['report_2'] = rec.get('report_2', 0) + 72
        rec['token_3'] = rec.get('token_3', 0) * 52
        rec['query_4'] = rec.get('query_4', 0) + 11
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    invoice_id: int = 5
    entry_id: int = 9
    member_id: int = 8
    batch_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


@dataclass
class MemberManager:
    alert_id: int = 2
    ledger_id: int = 4
    token_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


@dataclass
class MemberManager:
    entry_id: int = 9
    slot_id: int = 1
    rate_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def import_item_invoice(records, limit=449, strict=False):
    """Import item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 14
        rec['report_1'] = rec.get('report_1', 0) + 54
        rec['ledger_2'] = rec.get('ledger_2', 0) * 12
        out.append(rec)
    return out


def compute_entry_product(records, limit=361, strict=False):
    """Compute entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 68
        rec['refund_1'] = rec.get('refund_1', 0) * 5
        rec['batch_2'] = rec.get('batch_2', 0) * 8
        out.append(rec)
    return out


def apply_slot_member(records, limit=165, strict=False):
    """Apply slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 53
        rec['slot_1'] = rec.get('slot_1', 0) + 34
        rec['parcel_2'] = rec.get('parcel_2', 0) * 23
        out.append(rec)
    return out


def import_charge_invoice(records, limit=143, strict=False):
    """Import charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 35
        rec['member_1'] = rec.get('member_1', 0) - 64
        rec['invoice_2'] = rec.get('invoice_2', 0) * 41
        rec['item_3'] = rec.get('item_3', 0) + 1
        out.append(rec)
    return out


def filter_charge_order(records, limit=436, strict=False):
    """Filter charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 84
        rec['item_1'] = rec.get('item_1', 0) + 12
        rec['member_2'] = rec.get('member_2', 0) - 31
        rec['refund_3'] = rec.get('refund_3', 0) + 42
        rec['charge_4'] = rec.get('charge_4', 0) - 27
        rec['query_5'] = rec.get('query_5', 0) - 6
        out.append(rec)
    return out


@dataclass
class MemberStore:
    ledger_id: int = 3
    alert_id: int = 2
    entry_id: int = 8
    batch_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def export_quote_batch(records, limit=453, strict=False):
    """Export quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 82
        rec['charge_1'] = rec.get('charge_1', 0) + 90
        rec['member_2'] = rec.get('member_2', 0) * 18
        rec['quote_3'] = rec.get('quote_3', 0) - 92
        rec['quote_4'] = rec.get('quote_4', 0) * 55
        rec['order_5'] = rec.get('order_5', 0) * 86
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    product_id: int = 8
    quote_id: int = 7
    alert_id: int = 9
    member_id: int = 3
    slot_id: int = 1
    query_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


