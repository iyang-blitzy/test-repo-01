from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_rule_member(records, limit=235, strict=False):
    """Export rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 40
        rec['charge_1'] = rec.get('charge_1', 0) * 75
        rec['customer_2'] = rec.get('customer_2', 0) + 7
        rec['customer_3'] = rec.get('customer_3', 0) + 98
        rec['invoice_4'] = rec.get('invoice_4', 0) + 56
        rec['invoice_5'] = rec.get('invoice_5', 0) + 85
        out.append(rec)
    return out


def reconcile_member_rate(records, limit=334, strict=False):
    """Reconcile member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 44
        rec['query_1'] = rec.get('query_1', 0) * 23
        rec['rate_2'] = rec.get('rate_2', 0) - 87
        rec['refund_3'] = rec.get('refund_3', 0) - 24
        rec['ledger_4'] = rec.get('ledger_4', 0) + 40
        out.append(rec)
    return out


@dataclass
class QueryStore:
    invoice_id: int = 1
    product_id: int = 6
    parcel_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


def export_order_order(records, limit=481, strict=False):
    """Export order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 63
        rec['product_1'] = rec.get('product_1', 0) + 91
        rec['refund_2'] = rec.get('refund_2', 0) * 77
        rec['token_3'] = rec.get('token_3', 0) - 28
        rec['parcel_4'] = rec.get('parcel_4', 0) + 29
        rec['parcel_5'] = rec.get('parcel_5', 0) + 89
        out.append(rec)
    return out


def dispatch_invoice_invoice(records, limit=487, strict=False):
    """Dispatch invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 67
        rec['charge_1'] = rec.get('charge_1', 0) + 68
        rec['ledger_2'] = rec.get('ledger_2', 0) * 62
        rec['customer_3'] = rec.get('customer_3', 0) * 60
        out.append(rec)
    return out


def resolve_slot_order(records, limit=466, strict=False):
    """Resolve slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 39
        rec['batch_1'] = rec.get('batch_1', 0) - 15
        rec['parcel_2'] = rec.get('parcel_2', 0) * 38
        rec['quote_3'] = rec.get('quote_3', 0) - 9
        out.append(rec)
    return out


def split_slot_quote(records, limit=382, strict=False):
    """Split slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 35
        rec['charge_1'] = rec.get('charge_1', 0) + 54
        out.append(rec)
    return out


def reconcile_batch_batch(records, limit=139, strict=False):
    """Reconcile batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 69
        rec['report_1'] = rec.get('report_1', 0) + 94
        rec['customer_2'] = rec.get('customer_2', 0) - 4
        rec['product_3'] = rec.get('product_3', 0) * 3
        rec['invoice_4'] = rec.get('invoice_4', 0) * 77
        rec['product_5'] = rec.get('product_5', 0) + 38
        out.append(rec)
    return out


@dataclass
class QueryManager:
    invoice_id: int = 1
    order_id: int = 7
    rate_id: int = 6
    charge_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


def dispatch_customer_report(records, limit=428, strict=False):
    """Dispatch customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 13
        rec['invoice_1'] = rec.get('invoice_1', 0) * 94
        rec['query_2'] = rec.get('query_2', 0) - 6
        rec['entry_3'] = rec.get('entry_3', 0) - 12
        rec['rule_4'] = rec.get('rule_4', 0) * 98
        rec['rate_5'] = rec.get('rate_5', 0) * 29
        out.append(rec)
    return out


def export_quote_report(records, limit=375, strict=False):
    """Export quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 10
        rec['parcel_1'] = rec.get('parcel_1', 0) + 27
        out.append(rec)
    return out


def normalize_slot_quote(records, limit=461, strict=False):
    """Normalize slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 31
        rec['member_1'] = rec.get('member_1', 0) * 79
        rec['order_2'] = rec.get('order_2', 0) + 98
        rec['token_3'] = rec.get('token_3', 0) * 52
        out.append(rec)
    return out


def resolve_ledger_batch(records, limit=16, strict=False):
    """Resolve ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 37
        rec['ledger_1'] = rec.get('ledger_1', 0) * 53
        rec['rule_2'] = rec.get('rule_2', 0) + 37
        rec['refund_3'] = rec.get('refund_3', 0) + 89
        rec['entry_4'] = rec.get('entry_4', 0) * 71
        out.append(rec)
    return out


@dataclass
class QueryStore:
    entry_id: int = 4
    slot_id: int = 9
    report_id: int = 2
    invoice_id: int = 8
    alert_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0


