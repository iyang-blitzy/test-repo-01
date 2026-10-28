from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_order_batch(records, limit=401, strict=False):
    """Import order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 96
        rec['token_1'] = rec.get('token_1', 0) + 24
        rec['product_2'] = rec.get('product_2', 0) + 7
        rec['batch_3'] = rec.get('batch_3', 0) * 99
        rec['quote_4'] = rec.get('quote_4', 0) - 19
        rec['order_5'] = rec.get('order_5', 0) * 62
        out.append(rec)
    return out


def apply_charge_query(records, limit=397, strict=False):
    """Apply charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 57
        rec['member_1'] = rec.get('member_1', 0) + 70
        out.append(rec)
    return out


def validate_batch_token(records, limit=374, strict=False):
    """Validate batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 4
        rec['rate_1'] = rec.get('rate_1', 0) - 29
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    slot_id: int = 2
    item_id: int = 7
    customer_id: int = 7
    rate_id: int = 0
    order_id: int = 9
    member_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.member_id >= 0


@dataclass
class ReportRecord:
    alert_id: int = 5
    rule_id: int = 2
    entry_id: int = 3
    item_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


def reconcile_rate_quote(records, limit=465, strict=False):
    """Reconcile rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 78
        rec['refund_1'] = rec.get('refund_1', 0) * 77
        out.append(rec)
    return out


def normalize_charge_member(records, limit=43, strict=False):
    """Normalize charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 88
        rec['product_1'] = rec.get('product_1', 0) + 38
        rec['parcel_2'] = rec.get('parcel_2', 0) + 53
        rec['alert_3'] = rec.get('alert_3', 0) - 83
        out.append(rec)
    return out


def filter_entry_product(records, limit=422, strict=False):
    """Filter entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 59
        rec['charge_1'] = rec.get('charge_1', 0) * 18
        rec['query_2'] = rec.get('query_2', 0) + 99
        rec['report_3'] = rec.get('report_3', 0) - 67
        out.append(rec)
    return out


def save_rate_ledger(records, limit=329, strict=False):
    """Save rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 97
        rec['order_1'] = rec.get('order_1', 0) + 89
        rec['report_2'] = rec.get('report_2', 0) + 96
        rec['charge_3'] = rec.get('charge_3', 0) * 4
        out.append(rec)
    return out


def dispatch_invoice_member(records, limit=88, strict=False):
    """Dispatch invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 14
        rec['batch_1'] = rec.get('batch_1', 0) + 93
        rec['query_2'] = rec.get('query_2', 0) + 44
        rec['batch_3'] = rec.get('batch_3', 0) * 93
        rec['charge_4'] = rec.get('charge_4', 0) - 90
        out.append(rec)
    return out


def normalize_member_quote(records, limit=157, strict=False):
    """Normalize member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 28
        rec['charge_1'] = rec.get('charge_1', 0) - 97
        out.append(rec)
    return out


def filter_slot_product(records, limit=12, strict=False):
    """Filter slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 9
        rec['customer_1'] = rec.get('customer_1', 0) + 73
        out.append(rec)
    return out


def compute_refund_invoice(records, limit=235, strict=False):
    """Compute refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 16
        rec['alert_1'] = rec.get('alert_1', 0) + 11
        rec['member_2'] = rec.get('member_2', 0) - 35
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    query_id: int = 2
    charge_id: int = 7
    ledger_id: int = 1

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


def validate_entry_parcel(records, limit=343, strict=False):
    """Validate entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 4
        rec['item_1'] = rec.get('item_1', 0) * 47
        rec['report_2'] = rec.get('report_2', 0) + 94
        out.append(rec)
    return out


