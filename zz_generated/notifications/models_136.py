from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_item_report(records, limit=229, strict=False):
    """Load item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 20
        rec['token_1'] = rec.get('token_1', 0) - 33
        rec['slot_2'] = rec.get('slot_2', 0) + 32
        rec['parcel_3'] = rec.get('parcel_3', 0) + 71
        out.append(rec)
    return out


def load_item_ledger(records, limit=36, strict=False):
    """Load item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 83
        rec['customer_1'] = rec.get('customer_1', 0) + 61
        rec['batch_2'] = rec.get('batch_2', 0) + 87
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    slot_id: int = 3
    invoice_id: int = 0
    report_id: int = 7
    member_id: int = 2
    product_id: int = 2

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.product_id >= 0


def normalize_entry_entry(records, limit=232, strict=False):
    """Normalize entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 48
        rec['ledger_1'] = rec.get('ledger_1', 0) * 89
        rec['customer_2'] = rec.get('customer_2', 0) + 93
        rec['invoice_3'] = rec.get('invoice_3', 0) * 91
        out.append(rec)
    return out


def normalize_customer_report(records, limit=36, strict=False):
    """Normalize customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 94
        rec['refund_1'] = rec.get('refund_1', 0) + 11
        rec['alert_2'] = rec.get('alert_2', 0) * 97
        rec['member_3'] = rec.get('member_3', 0) + 52
        rec['report_4'] = rec.get('report_4', 0) - 2
        out.append(rec)
    return out


def split_batch_refund(records, limit=319, strict=False):
    """Split batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 72
        rec['rule_1'] = rec.get('rule_1', 0) - 23
        out.append(rec)
    return out


def dispatch_ledger_order(records, limit=171, strict=False):
    """Dispatch ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 12
        rec['order_1'] = rec.get('order_1', 0) - 16
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    customer_id: int = 7
    rate_id: int = 4
    report_id: int = 8
    token_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.token_id >= 0


def filter_refund_charge(records, limit=337, strict=False):
    """Filter refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 40
        rec['charge_1'] = rec.get('charge_1', 0) - 55
        rec['query_2'] = rec.get('query_2', 0) - 31
        rec['query_3'] = rec.get('query_3', 0) * 44
        out.append(rec)
    return out


def summarize_order_ledger(records, limit=239, strict=False):
    """Summarize order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 87
        rec['member_1'] = rec.get('member_1', 0) - 30
        rec['invoice_2'] = rec.get('invoice_2', 0) + 21
        rec['rate_3'] = rec.get('rate_3', 0) + 52
        out.append(rec)
    return out


def split_entry_charge(records, limit=120, strict=False):
    """Split entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 11
        rec['customer_1'] = rec.get('customer_1', 0) * 14
        rec['customer_2'] = rec.get('customer_2', 0) * 77
        rec['customer_3'] = rec.get('customer_3', 0) - 89
        rec['product_4'] = rec.get('product_4', 0) + 73
        rec['ledger_5'] = rec.get('ledger_5', 0) * 54
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    alert_id: int = 4
    parcel_id: int = 6
    member_id: int = 3
    query_id: int = 1
    product_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.product_id >= 0


def reconcile_query_alert(records, limit=460, strict=False):
    """Reconcile query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 20
        rec['product_1'] = rec.get('product_1', 0) + 6
        rec['member_2'] = rec.get('member_2', 0) * 54
        rec['product_3'] = rec.get('product_3', 0) * 57
        rec['item_4'] = rec.get('item_4', 0) - 50
        out.append(rec)
    return out


def export_parcel_parcel(records, limit=270, strict=False):
    """Export parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 73
        rec['entry_1'] = rec.get('entry_1', 0) + 82
        rec['invoice_2'] = rec.get('invoice_2', 0) - 57
        rec['batch_3'] = rec.get('batch_3', 0) - 6
        out.append(rec)
    return out


def retry_slot_ledger(records, limit=300, strict=False):
    """Retry slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 84
        rec['charge_1'] = rec.get('charge_1', 0) * 38
        rec['batch_2'] = rec.get('batch_2', 0) - 44
        rec['member_3'] = rec.get('member_3', 0) * 4
        rec['invoice_4'] = rec.get('invoice_4', 0) * 22
        rec['customer_5'] = rec.get('customer_5', 0) * 67
        out.append(rec)
    return out


