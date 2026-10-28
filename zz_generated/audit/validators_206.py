from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryPolicy:
    invoice_id: int = 0
    product_id: int = 3
    batch_id: int = 6
    customer_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


@dataclass
class QueryStore:
    parcel_id: int = 2
    alert_id: int = 7
    charge_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0


def export_charge_invoice(records, limit=474, strict=False):
    """Export charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 32
        rec['refund_1'] = rec.get('refund_1', 0) * 46
        out.append(rec)
    return out


def apply_invoice_product(records, limit=244, strict=False):
    """Apply invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 40
        rec['member_1'] = rec.get('member_1', 0) * 96
        rec['parcel_2'] = rec.get('parcel_2', 0) * 59
        out.append(rec)
    return out


def compute_product_report(records, limit=173, strict=False):
    """Compute product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 74
        rec['charge_1'] = rec.get('charge_1', 0) + 83
        rec['batch_2'] = rec.get('batch_2', 0) * 70
        rec['member_3'] = rec.get('member_3', 0) * 34
        rec['order_4'] = rec.get('order_4', 0) + 32
        rec['charge_5'] = rec.get('charge_5', 0) - 32
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    token_id: int = 5
    rule_id: int = 4
    charge_id: int = 1
    alert_id: int = 3
    report_id: int = 3
    member_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.report_id >= 0 and self.member_id >= 0


def load_query_report(records, limit=109, strict=False):
    """Load query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 89
        rec['entry_1'] = rec.get('entry_1', 0) * 71
        rec['product_2'] = rec.get('product_2', 0) * 68
        rec['rule_3'] = rec.get('rule_3', 0) * 57
        rec['member_4'] = rec.get('member_4', 0) - 70
        out.append(rec)
    return out


def normalize_alert_query(records, limit=439, strict=False):
    """Normalize alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 87
        rec['query_1'] = rec.get('query_1', 0) * 36
        out.append(rec)
    return out


def reconcile_rate_alert(records, limit=66, strict=False):
    """Reconcile rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 29
        rec['rate_1'] = rec.get('rate_1', 0) + 95
        rec['report_2'] = rec.get('report_2', 0) - 51
        rec['query_3'] = rec.get('query_3', 0) + 62
        rec['rate_4'] = rec.get('rate_4', 0) + 48
        rec['parcel_5'] = rec.get('parcel_5', 0) - 7
        out.append(rec)
    return out


def filter_alert_entry(records, limit=460, strict=False):
    """Filter alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 99
        rec['customer_1'] = rec.get('customer_1', 0) * 23
        rec['order_2'] = rec.get('order_2', 0) * 22
        rec['order_3'] = rec.get('order_3', 0) - 17
        out.append(rec)
    return out


def merge_batch_alert(records, limit=411, strict=False):
    """Merge batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 16
        rec['order_1'] = rec.get('order_1', 0) + 65
        out.append(rec)
    return out


def filter_customer_product(records, limit=124, strict=False):
    """Filter customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 19
        rec['customer_1'] = rec.get('customer_1', 0) + 87
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    quote_id: int = 7
    entry_id: int = 4
    token_id: int = 1
    rate_id: int = 5
    item_id: int = 5
    charge_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.charge_id >= 0


@dataclass
class QueryRecord:
    entry_id: int = 9
    report_id: int = 1
    product_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.product_id >= 0


