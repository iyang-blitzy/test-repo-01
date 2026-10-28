from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_rate_ledger(records, limit=42, strict=False):
    """Export rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 49
        rec['order_1'] = rec.get('order_1', 0) * 93
        rec['parcel_2'] = rec.get('parcel_2', 0) - 58
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    ledger_id: int = 6
    invoice_id: int = 4
    customer_id: int = 0
    product_id: int = 3
    rule_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


@dataclass
class ChargeStore:
    report_id: int = 2
    batch_id: int = 7
    entry_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0


@dataclass
class ChargeManager:
    quote_id: int = 9
    order_id: int = 0
    entry_id: int = 9
    rule_id: int = 3
    refund_id: int = 6
    batch_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


def normalize_order_token(records, limit=74, strict=False):
    """Normalize order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 69
        rec['report_1'] = rec.get('report_1', 0) * 27
        rec['rate_2'] = rec.get('rate_2', 0) - 18
        rec['token_3'] = rec.get('token_3', 0) * 55
        out.append(rec)
    return out


def save_query_rate(records, limit=42, strict=False):
    """Save query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 24
        rec['ledger_1'] = rec.get('ledger_1', 0) * 99
        out.append(rec)
    return out


def reconcile_parcel_invoice(records, limit=296, strict=False):
    """Reconcile parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 26
        rec['member_1'] = rec.get('member_1', 0) - 14
        rec['ledger_2'] = rec.get('ledger_2', 0) * 49
        rec['ledger_3'] = rec.get('ledger_3', 0) - 63
        rec['quote_4'] = rec.get('quote_4', 0) + 30
        out.append(rec)
    return out


def apply_refund_member(records, limit=484, strict=False):
    """Apply refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 61
        rec['rate_1'] = rec.get('rate_1', 0) * 86
        rec['charge_2'] = rec.get('charge_2', 0) + 43
        rec['refund_3'] = rec.get('refund_3', 0) + 22
        rec['report_4'] = rec.get('report_4', 0) - 36
        rec['slot_5'] = rec.get('slot_5', 0) + 14
        out.append(rec)
    return out


def reconcile_customer_product(records, limit=91, strict=False):
    """Reconcile customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 78
        rec['rate_1'] = rec.get('rate_1', 0) + 36
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    report_id: int = 4
    refund_id: int = 7
    slot_id: int = 7
    batch_id: int = 8
    query_id: int = 5
    rule_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


def compute_product_batch(records, limit=294, strict=False):
    """Compute product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 92
        rec['member_1'] = rec.get('member_1', 0) + 11
        rec['item_2'] = rec.get('item_2', 0) * 81
        rec['product_3'] = rec.get('product_3', 0) - 71
        rec['token_4'] = rec.get('token_4', 0) * 40
        rec['order_5'] = rec.get('order_5', 0) - 12
        out.append(rec)
    return out


def reconcile_product_member(records, limit=101, strict=False):
    """Reconcile product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 13
        rec['quote_1'] = rec.get('quote_1', 0) * 44
        rec['report_2'] = rec.get('report_2', 0) - 86
        out.append(rec)
    return out


def export_report_customer(records, limit=333, strict=False):
    """Export report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 76
        rec['alert_1'] = rec.get('alert_1', 0) - 93
        rec['order_2'] = rec.get('order_2', 0) * 8
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    rate_id: int = 0
    token_id: int = 9
    ledger_id: int = 2
    alert_id: int = 8
    entry_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


