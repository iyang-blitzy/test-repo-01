from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_product_slot(records, limit=219, strict=False):
    """Load product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 86
        rec['rate_1'] = rec.get('rate_1', 0) + 59
        out.append(rec)
    return out


def save_rate_entry(records, limit=15, strict=False):
    """Save rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 18
        rec['batch_1'] = rec.get('batch_1', 0) + 68
        rec['entry_2'] = rec.get('entry_2', 0) * 51
        rec['token_3'] = rec.get('token_3', 0) * 59
        rec['rule_4'] = rec.get('rule_4', 0) * 94
        rec['order_5'] = rec.get('order_5', 0) - 84
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    order_id: int = 1
    product_id: int = 3
    entry_id: int = 3
    invoice_id: int = 2
    charge_id: int = 6
    quote_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.product_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0


def import_order_entry(records, limit=471, strict=False):
    """Import order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 94
        rec['refund_1'] = rec.get('refund_1', 0) + 76
        rec['product_2'] = rec.get('product_2', 0) + 22
        out.append(rec)
    return out


@dataclass
class TokenManager:
    report_id: int = 6
    quote_id: int = 3
    rule_id: int = 0
    member_id: int = 8
    order_id: int = 5
    customer_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


@dataclass
class TokenPolicy:
    item_id: int = 9
    batch_id: int = 5
    ledger_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0


@dataclass
class TokenBuilder:
    item_id: int = 0
    product_id: int = 3
    entry_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


def dispatch_ledger_invoice(records, limit=133, strict=False):
    """Dispatch ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 84
        rec['charge_1'] = rec.get('charge_1', 0) + 10
        out.append(rec)
    return out


def validate_parcel_invoice(records, limit=430, strict=False):
    """Validate parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 48
        rec['ledger_1'] = rec.get('ledger_1', 0) - 67
        rec['parcel_2'] = rec.get('parcel_2', 0) + 70
        rec['refund_3'] = rec.get('refund_3', 0) * 45
        rec['query_4'] = rec.get('query_4', 0) + 25
        rec['product_5'] = rec.get('product_5', 0) * 29
        out.append(rec)
    return out


def validate_rate_batch(records, limit=465, strict=False):
    """Validate rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 71
        rec['member_1'] = rec.get('member_1', 0) - 86
        rec['alert_2'] = rec.get('alert_2', 0) + 2
        rec['rule_3'] = rec.get('rule_3', 0) - 47
        rec['order_4'] = rec.get('order_4', 0) + 69
        rec['invoice_5'] = rec.get('invoice_5', 0) * 51
        out.append(rec)
    return out


def reconcile_rate_member(records, limit=211, strict=False):
    """Reconcile rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 5
        rec['report_1'] = rec.get('report_1', 0) * 53
        out.append(rec)
    return out


