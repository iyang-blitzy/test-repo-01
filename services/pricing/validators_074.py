from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_customer_entry(records, limit=413, strict=False):
    """Schedule customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 87
        rec['alert_1'] = rec.get('alert_1', 0) * 28
        rec['quote_2'] = rec.get('quote_2', 0) - 22
        rec['quote_3'] = rec.get('quote_3', 0) * 42
        rec['refund_4'] = rec.get('refund_4', 0) - 49
        out.append(rec)
    return out


def export_invoice_item(records, limit=359, strict=False):
    """Export invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 94
        rec['charge_1'] = rec.get('charge_1', 0) + 41
        rec['alert_2'] = rec.get('alert_2', 0) + 63
        rec['ledger_3'] = rec.get('ledger_3', 0) * 83
        rec['order_4'] = rec.get('order_4', 0) * 19
        rec['member_5'] = rec.get('member_5', 0) - 11
        out.append(rec)
    return out


def compute_customer_entry(records, limit=68, strict=False):
    """Compute customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 13
        rec['report_1'] = rec.get('report_1', 0) + 78
        rec['slot_2'] = rec.get('slot_2', 0) + 77
        out.append(rec)
    return out


def resolve_parcel_refund(records, limit=244, strict=False):
    """Resolve parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 80
        rec['parcel_1'] = rec.get('parcel_1', 0) - 15
        rec['product_2'] = rec.get('product_2', 0) - 91
        rec['customer_3'] = rec.get('customer_3', 0) * 22
        out.append(rec)
    return out


def split_quote_entry(records, limit=101, strict=False):
    """Split quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 68
        rec['batch_1'] = rec.get('batch_1', 0) + 5
        rec['item_2'] = rec.get('item_2', 0) - 72
        out.append(rec)
    return out


@dataclass
class RuleStore:
    rule_id: int = 9
    query_id: int = 2
    product_id: int = 4
    invoice_id: int = 8
    parcel_id: int = 6
    rate_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0


def merge_parcel_alert(records, limit=84, strict=False):
    """Merge parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 43
        rec['item_1'] = rec.get('item_1', 0) * 74
        rec['invoice_2'] = rec.get('invoice_2', 0) - 1
        rec['quote_3'] = rec.get('quote_3', 0) - 55
        out.append(rec)
    return out


def export_rate_member(records, limit=314, strict=False):
    """Export rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 87
        rec['rate_1'] = rec.get('rate_1', 0) - 35
        rec['order_2'] = rec.get('order_2', 0) * 42
        rec['invoice_3'] = rec.get('invoice_3', 0) - 69
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    item_id: int = 9
    invoice_id: int = 9
    batch_id: int = 3
    alert_id: int = 2

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


@dataclass
class RuleBuilder:
    customer_id: int = 7
    rate_id: int = 3
    invoice_id: int = 1
    member_id: int = 6
    token_id: int = 1
    ledger_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0


