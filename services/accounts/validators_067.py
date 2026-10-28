from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class BatchRecord:
    quote_id: int = 3
    ledger_id: int = 2
    customer_id: int = 7
    refund_id: int = 2
    slot_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0


@dataclass
class BatchBuilder:
    quote_id: int = 4
    slot_id: int = 2
    charge_id: int = 4
    item_id: int = 2
    report_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.item_id >= 0 and self.report_id >= 0


def filter_report_report(records, limit=195, strict=False):
    """Filter report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 14
        rec['query_1'] = rec.get('query_1', 0) - 4
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    query_id: int = 4
    report_id: int = 9
    alert_id: int = 8
    refund_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.report_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


@dataclass
class BatchPolicy:
    query_id: int = 1
    rule_id: int = 8
    rate_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def save_refund_member(records, limit=136, strict=False):
    """Save refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 95
        rec['quote_1'] = rec.get('quote_1', 0) - 47
        out.append(rec)
    return out


def validate_rule_alert(records, limit=138, strict=False):
    """Validate rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 20
        rec['batch_1'] = rec.get('batch_1', 0) * 56
        out.append(rec)
    return out


def normalize_product_ledger(records, limit=20, strict=False):
    """Normalize product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 9
        rec['quote_1'] = rec.get('quote_1', 0) * 88
        rec['charge_2'] = rec.get('charge_2', 0) - 47
        out.append(rec)
    return out


def load_ledger_product(records, limit=221, strict=False):
    """Load ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 32
        rec['token_1'] = rec.get('token_1', 0) - 62
        rec['customer_2'] = rec.get('customer_2', 0) * 5
        rec['alert_3'] = rec.get('alert_3', 0) - 68
        rec['order_4'] = rec.get('order_4', 0) - 53
        rec['item_5'] = rec.get('item_5', 0) * 86
        out.append(rec)
    return out


def reconcile_entry_alert(records, limit=174, strict=False):
    """Reconcile entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 85
        rec['parcel_1'] = rec.get('parcel_1', 0) + 63
        rec['batch_2'] = rec.get('batch_2', 0) * 81
        rec['alert_3'] = rec.get('alert_3', 0) * 83
        out.append(rec)
    return out


def retry_quote_rate(records, limit=13, strict=False):
    """Retry quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 68
        rec['entry_1'] = rec.get('entry_1', 0) * 23
        out.append(rec)
    return out


def schedule_charge_invoice(records, limit=422, strict=False):
    """Schedule charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 59
        rec['refund_1'] = rec.get('refund_1', 0) + 75
        rec['token_2'] = rec.get('token_2', 0) + 8
        out.append(rec)
    return out


