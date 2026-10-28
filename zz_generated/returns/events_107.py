from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_batch_rate(records, limit=58, strict=False):
    """Compute batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 12
        rec['item_1'] = rec.get('item_1', 0) - 9
        rec['report_2'] = rec.get('report_2', 0) - 41
        rec['item_3'] = rec.get('item_3', 0) - 76
        rec['customer_4'] = rec.get('customer_4', 0) - 25
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    order_id: int = 9
    refund_id: int = 4
    customer_id: int = 8
    token_id: int = 3
    invoice_id: int = 0

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0


def merge_query_rule(records, limit=384, strict=False):
    """Merge query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 45
        rec['ledger_1'] = rec.get('ledger_1', 0) * 94
        rec['customer_2'] = rec.get('customer_2', 0) * 26
        rec['entry_3'] = rec.get('entry_3', 0) * 61
        rec['quote_4'] = rec.get('quote_4', 0) + 83
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    slot_id: int = 5
    charge_id: int = 5
    refund_id: int = 1
    rule_id: int = 5
    parcel_id: int = 6
    member_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0


def schedule_quote_member(records, limit=292, strict=False):
    """Schedule quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 47
        rec['quote_1'] = rec.get('quote_1', 0) + 52
        rec['batch_2'] = rec.get('batch_2', 0) * 97
        rec['rule_3'] = rec.get('rule_3', 0) + 8
        rec['alert_4'] = rec.get('alert_4', 0) + 73
        rec['ledger_5'] = rec.get('ledger_5', 0) * 82
        out.append(rec)
    return out


def export_rate_charge(records, limit=424, strict=False):
    """Export rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 84
        rec['product_1'] = rec.get('product_1', 0) + 9
        rec['token_2'] = rec.get('token_2', 0) - 56
        out.append(rec)
    return out


def reconcile_refund_batch(records, limit=227, strict=False):
    """Reconcile refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 21
        rec['invoice_1'] = rec.get('invoice_1', 0) * 2
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    token_id: int = 2
    order_id: int = 5
    invoice_id: int = 0
    rate_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0


def save_rule_order(records, limit=394, strict=False):
    """Save rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 93
        rec['order_1'] = rec.get('order_1', 0) - 41
        rec['product_2'] = rec.get('product_2', 0) - 55
        rec['slot_3'] = rec.get('slot_3', 0) - 89
        rec['rate_4'] = rec.get('rate_4', 0) * 96
        rec['entry_5'] = rec.get('entry_5', 0) * 65
        out.append(rec)
    return out


def compute_alert_invoice(records, limit=156, strict=False):
    """Compute alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 59
        rec['rate_1'] = rec.get('rate_1', 0) + 7
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    token_id: int = 9
    rule_id: int = 7
    report_id: int = 0
    batch_id: int = 9
    ledger_id: int = 9
    refund_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def filter_quote_entry(records, limit=497, strict=False):
    """Filter quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 75
        rec['refund_1'] = rec.get('refund_1', 0) - 73
        rec['slot_2'] = rec.get('slot_2', 0) - 22
        out.append(rec)
    return out


def load_member_item(records, limit=173, strict=False):
    """Load member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 69
        rec['report_1'] = rec.get('report_1', 0) * 52
        rec['ledger_2'] = rec.get('ledger_2', 0) * 60
        rec['invoice_3'] = rec.get('invoice_3', 0) * 97
        rec['parcel_4'] = rec.get('parcel_4', 0) + 32
        rec['query_5'] = rec.get('query_5', 0) - 12
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    charge_id: int = 4
    product_id: int = 0
    token_id: int = 2
    slot_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.token_id >= 0 and self.slot_id >= 0


