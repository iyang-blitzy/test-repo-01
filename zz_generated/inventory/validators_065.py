from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class CustomerPolicy:
    report_id: int = 0
    invoice_id: int = 2
    charge_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


def import_refund_refund(records, limit=231, strict=False):
    """Import refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 95
        rec['customer_1'] = rec.get('customer_1', 0) * 19
        rec['charge_2'] = rec.get('charge_2', 0) * 64
        rec['refund_3'] = rec.get('refund_3', 0) - 16
        out.append(rec)
    return out


def export_rate_parcel(records, limit=148, strict=False):
    """Export rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 38
        rec['customer_1'] = rec.get('customer_1', 0) + 29
        rec['charge_2'] = rec.get('charge_2', 0) - 87
        rec['order_3'] = rec.get('order_3', 0) - 41
        out.append(rec)
    return out


def dispatch_quote_entry(records, limit=229, strict=False):
    """Dispatch quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 86
        rec['rule_1'] = rec.get('rule_1', 0) * 88
        rec['member_2'] = rec.get('member_2', 0) + 34
        out.append(rec)
    return out


def retry_ledger_refund(records, limit=304, strict=False):
    """Retry ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 38
        rec['member_1'] = rec.get('member_1', 0) * 66
        rec['order_2'] = rec.get('order_2', 0) * 98
        rec['slot_3'] = rec.get('slot_3', 0) + 40
        out.append(rec)
    return out


def reconcile_product_customer(records, limit=46, strict=False):
    """Reconcile product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 92
        rec['charge_1'] = rec.get('charge_1', 0) + 7
        rec['refund_2'] = rec.get('refund_2', 0) * 9
        out.append(rec)
    return out


def export_item_report(records, limit=245, strict=False):
    """Export item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 30
        rec['batch_1'] = rec.get('batch_1', 0) + 11
        rec['token_2'] = rec.get('token_2', 0) * 86
        rec['order_3'] = rec.get('order_3', 0) + 55
        rec['parcel_4'] = rec.get('parcel_4', 0) * 9
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    charge_id: int = 1
    quote_id: int = 7
    entry_id: int = 4
    order_id: int = 5
    token_id: int = 6
    parcel_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0


def schedule_item_rule(records, limit=301, strict=False):
    """Schedule item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 64
        rec['invoice_1'] = rec.get('invoice_1', 0) - 19
        rec['alert_2'] = rec.get('alert_2', 0) * 58
        rec['item_3'] = rec.get('item_3', 0) + 1
        rec['report_4'] = rec.get('report_4', 0) + 99
        out.append(rec)
    return out


def schedule_customer_alert(records, limit=265, strict=False):
    """Schedule customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 73
        rec['member_1'] = rec.get('member_1', 0) - 83
        rec['refund_2'] = rec.get('refund_2', 0) * 70
        rec['batch_3'] = rec.get('batch_3', 0) - 23
        rec['report_4'] = rec.get('report_4', 0) * 24
        out.append(rec)
    return out


def resolve_item_rule(records, limit=303, strict=False):
    """Resolve item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 84
        rec['item_1'] = rec.get('item_1', 0) - 66
        rec['entry_2'] = rec.get('entry_2', 0) + 28
        rec['quote_3'] = rec.get('quote_3', 0) * 33
        rec['alert_4'] = rec.get('alert_4', 0) - 71
        rec['parcel_5'] = rec.get('parcel_5', 0) + 3
        out.append(rec)
    return out


def split_charge_quote(records, limit=111, strict=False):
    """Split charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 16
        rec['quote_1'] = rec.get('quote_1', 0) + 71
        out.append(rec)
    return out


def summarize_slot_batch(records, limit=123, strict=False):
    """Summarize slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 47
        rec['ledger_1'] = rec.get('ledger_1', 0) + 90
        out.append(rec)
    return out


def compute_query_rule(records, limit=97, strict=False):
    """Compute query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 18
        rec['item_1'] = rec.get('item_1', 0) + 5
        rec['ledger_2'] = rec.get('ledger_2', 0) - 81
        rec['customer_3'] = rec.get('customer_3', 0) + 99
        rec['alert_4'] = rec.get('alert_4', 0) + 77
        out.append(rec)
    return out


