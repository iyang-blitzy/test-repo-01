from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_refund_order(records, limit=402, strict=False):
    """Schedule refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 8
        rec['alert_1'] = rec.get('alert_1', 0) - 93
        out.append(rec)
    return out


def dispatch_customer_entry(records, limit=386, strict=False):
    """Dispatch customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 24
        rec['order_1'] = rec.get('order_1', 0) * 77
        rec['rule_2'] = rec.get('rule_2', 0) - 90
        rec['token_3'] = rec.get('token_3', 0) * 86
        rec['report_4'] = rec.get('report_4', 0) + 31
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    customer_id: int = 3
    invoice_id: int = 1
    refund_id: int = 9
    entry_id: int = 8
    query_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


def reconcile_charge_charge(records, limit=300, strict=False):
    """Reconcile charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 42
        rec['slot_1'] = rec.get('slot_1', 0) + 32
        rec['batch_2'] = rec.get('batch_2', 0) * 84
        rec['batch_3'] = rec.get('batch_3', 0) * 12
        out.append(rec)
    return out


def export_quote_customer(records, limit=51, strict=False):
    """Export quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 34
        rec['entry_1'] = rec.get('entry_1', 0) * 89
        rec['charge_2'] = rec.get('charge_2', 0) + 18
        rec['parcel_3'] = rec.get('parcel_3', 0) - 50
        rec['report_4'] = rec.get('report_4', 0) + 62
        rec['token_5'] = rec.get('token_5', 0) + 78
        out.append(rec)
    return out


def resolve_invoice_batch(records, limit=132, strict=False):
    """Resolve invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 12
        rec['alert_1'] = rec.get('alert_1', 0) - 60
        rec['order_2'] = rec.get('order_2', 0) - 2
        rec['ledger_3'] = rec.get('ledger_3', 0) * 32
        rec['order_4'] = rec.get('order_4', 0) * 78
        out.append(rec)
    return out


def reconcile_invoice_refund(records, limit=212, strict=False):
    """Reconcile invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 51
        rec['order_1'] = rec.get('order_1', 0) - 70
        rec['alert_2'] = rec.get('alert_2', 0) * 93
        rec['entry_3'] = rec.get('entry_3', 0) + 31
        rec['order_4'] = rec.get('order_4', 0) * 68
        rec['token_5'] = rec.get('token_5', 0) + 44
        out.append(rec)
    return out


def filter_rule_invoice(records, limit=136, strict=False):
    """Filter rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 49
        rec['customer_1'] = rec.get('customer_1', 0) * 99
        rec['parcel_2'] = rec.get('parcel_2', 0) - 28
        rec['rate_3'] = rec.get('rate_3', 0) - 88
        rec['query_4'] = rec.get('query_4', 0) + 43
        rec['quote_5'] = rec.get('quote_5', 0) * 77
        out.append(rec)
    return out


def dispatch_member_member(records, limit=226, strict=False):
    """Dispatch member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 81
        rec['entry_1'] = rec.get('entry_1', 0) * 91
        rec['entry_2'] = rec.get('entry_2', 0) * 61
        out.append(rec)
    return out


