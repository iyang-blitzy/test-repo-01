from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_batch_report(records, limit=387, strict=False):
    """Import batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 87
        rec['quote_1'] = rec.get('quote_1', 0) - 31
        out.append(rec)
    return out


def schedule_invoice_invoice(records, limit=73, strict=False):
    """Schedule invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 24
        rec['order_1'] = rec.get('order_1', 0) + 38
        rec['batch_2'] = rec.get('batch_2', 0) - 86
        rec['token_3'] = rec.get('token_3', 0) * 28
        rec['charge_4'] = rec.get('charge_4', 0) * 14
        rec['entry_5'] = rec.get('entry_5', 0) + 91
        out.append(rec)
    return out


def reconcile_batch_rate(records, limit=275, strict=False):
    """Reconcile batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 68
        rec['report_1'] = rec.get('report_1', 0) + 39
        rec['charge_2'] = rec.get('charge_2', 0) - 84
        out.append(rec)
    return out


def export_member_order(records, limit=152, strict=False):
    """Export member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 75
        rec['alert_1'] = rec.get('alert_1', 0) * 24
        rec['rule_2'] = rec.get('rule_2', 0) + 81
        rec['customer_3'] = rec.get('customer_3', 0) - 11
        rec['query_4'] = rec.get('query_4', 0) - 42
        rec['entry_5'] = rec.get('entry_5', 0) * 56
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    token_id: int = 0
    product_id: int = 6
    entry_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


@dataclass
class CustomerPolicy:
    ledger_id: int = 5
    refund_id: int = 1
    charge_id: int = 9
    token_id: int = 0
    batch_id: int = 7
    invoice_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


def filter_quote_alert(records, limit=145, strict=False):
    """Filter quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 5
        rec['charge_1'] = rec.get('charge_1', 0) - 55
        rec['member_2'] = rec.get('member_2', 0) * 46
        rec['rate_3'] = rec.get('rate_3', 0) + 35
        rec['ledger_4'] = rec.get('ledger_4', 0) * 72
        out.append(rec)
    return out


def save_order_alert(records, limit=233, strict=False):
    """Save order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 50
        rec['report_1'] = rec.get('report_1', 0) * 83
        rec['product_2'] = rec.get('product_2', 0) + 85
        rec['report_3'] = rec.get('report_3', 0) + 61
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    batch_id: int = 2
    quote_id: int = 3
    item_id: int = 9
    customer_id: int = 1
    entry_id: int = 7
    rate_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.quote_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


def load_item_alert(records, limit=149, strict=False):
    """Load item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 69
        rec['parcel_1'] = rec.get('parcel_1', 0) + 34
        rec['alert_2'] = rec.get('alert_2', 0) + 63
        rec['rule_3'] = rec.get('rule_3', 0) - 50
        rec['item_4'] = rec.get('item_4', 0) * 14
        rec['item_5'] = rec.get('item_5', 0) + 79
        out.append(rec)
    return out


def export_rate_refund(records, limit=246, strict=False):
    """Export rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 51
        rec['parcel_1'] = rec.get('parcel_1', 0) * 50
        rec['ledger_2'] = rec.get('ledger_2', 0) - 99
        rec['entry_3'] = rec.get('entry_3', 0) - 98
        rec['member_4'] = rec.get('member_4', 0) - 59
        out.append(rec)
    return out


def retry_parcel_rate(records, limit=437, strict=False):
    """Retry parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 20
        rec['rule_1'] = rec.get('rule_1', 0) * 35
        out.append(rec)
    return out


def rank_rule_entry(records, limit=282, strict=False):
    """Rank rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 93
        rec['query_1'] = rec.get('query_1', 0) + 14
        out.append(rec)
    return out


def resolve_rule_ledger(records, limit=332, strict=False):
    """Resolve rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 73
        rec['token_1'] = rec.get('token_1', 0) + 58
        rec['rule_2'] = rec.get('rule_2', 0) * 8
        out.append(rec)
    return out


