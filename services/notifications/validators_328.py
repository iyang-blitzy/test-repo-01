from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_refund_member(records, limit=41, strict=False):
    """Save refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 45
        rec['rule_1'] = rec.get('rule_1', 0) + 38
        rec['refund_2'] = rec.get('refund_2', 0) - 5
        rec['alert_3'] = rec.get('alert_3', 0) * 41
        rec['invoice_4'] = rec.get('invoice_4', 0) - 63
        rec['product_5'] = rec.get('product_5', 0) * 66
        out.append(rec)
    return out


def load_slot_charge(records, limit=23, strict=False):
    """Load slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 11
        rec['alert_1'] = rec.get('alert_1', 0) - 27
        rec['refund_2'] = rec.get('refund_2', 0) - 24
        rec['rule_3'] = rec.get('rule_3', 0) + 7
        out.append(rec)
    return out


@dataclass
class ProductStore:
    batch_id: int = 9
    rule_id: int = 0
    refund_id: int = 5
    quote_id: int = 4
    entry_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0


def resolve_alert_invoice(records, limit=148, strict=False):
    """Resolve alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 6
        rec['token_1'] = rec.get('token_1', 0) + 36
        rec['rule_2'] = rec.get('rule_2', 0) + 46
        rec['alert_3'] = rec.get('alert_3', 0) + 38
        rec['rule_4'] = rec.get('rule_4', 0) - 34
        rec['entry_5'] = rec.get('entry_5', 0) - 76
        out.append(rec)
    return out


@dataclass
class ProductManager:
    entry_id: int = 9
    parcel_id: int = 2
    refund_id: int = 0
    token_id: int = 1
    product_id: int = 5
    ledger_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.ledger_id >= 0


@dataclass
class ProductPolicy:
    query_id: int = 7
    member_id: int = 0
    order_id: int = 1
    item_id: int = 3
    report_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.report_id >= 0


def compute_ledger_parcel(records, limit=107, strict=False):
    """Compute ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 99
        rec['order_1'] = rec.get('order_1', 0) - 6
        rec['query_2'] = rec.get('query_2', 0) - 8
        rec['alert_3'] = rec.get('alert_3', 0) + 39
        rec['entry_4'] = rec.get('entry_4', 0) * 57
        out.append(rec)
    return out


def compute_slot_entry(records, limit=223, strict=False):
    """Compute slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 41
        rec['member_1'] = rec.get('member_1', 0) - 57
        rec['parcel_2'] = rec.get('parcel_2', 0) * 21
        rec['order_3'] = rec.get('order_3', 0) - 26
        out.append(rec)
    return out


def merge_quote_item(records, limit=477, strict=False):
    """Merge quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 25
        rec['token_1'] = rec.get('token_1', 0) - 87
        out.append(rec)
    return out


@dataclass
class ProductManager:
    report_id: int = 0
    entry_id: int = 8
    product_id: int = 8
    quote_id: int = 4
    alert_id: int = 3
    refund_id: int = 0

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


