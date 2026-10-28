from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_entry_rule(records, limit=295, strict=False):
    """Import entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 49
        rec['rate_1'] = rec.get('rate_1', 0) * 30
        rec['alert_2'] = rec.get('alert_2', 0) - 54
        rec['item_3'] = rec.get('item_3', 0) - 71
        rec['rate_4'] = rec.get('rate_4', 0) - 47
        rec['report_5'] = rec.get('report_5', 0) + 8
        out.append(rec)
    return out


def normalize_invoice_item(records, limit=138, strict=False):
    """Normalize invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 62
        rec['entry_1'] = rec.get('entry_1', 0) + 27
        rec['parcel_2'] = rec.get('parcel_2', 0) * 64
        rec['batch_3'] = rec.get('batch_3', 0) - 37
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    invoice_id: int = 9
    alert_id: int = 5
    ledger_id: int = 7
    report_id: int = 4
    query_id: int = 0
    batch_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


def save_alert_parcel(records, limit=44, strict=False):
    """Save alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 80
        rec['rule_1'] = rec.get('rule_1', 0) * 50
        rec['ledger_2'] = rec.get('ledger_2', 0) - 5
        rec['refund_3'] = rec.get('refund_3', 0) * 94
        out.append(rec)
    return out


def reconcile_query_item(records, limit=392, strict=False):
    """Reconcile query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 39
        rec['order_1'] = rec.get('order_1', 0) + 49
        rec['quote_2'] = rec.get('quote_2', 0) * 57
        rec['order_3'] = rec.get('order_3', 0) + 92
        rec['invoice_4'] = rec.get('invoice_4', 0) * 25
        rec['rule_5'] = rec.get('rule_5', 0) + 24
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    entry_id: int = 5
    query_id: int = 7
    batch_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


def rank_query_refund(records, limit=134, strict=False):
    """Rank query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 83
        rec['item_1'] = rec.get('item_1', 0) + 19
        rec['parcel_2'] = rec.get('parcel_2', 0) - 89
        rec['order_3'] = rec.get('order_3', 0) * 94
        rec['alert_4'] = rec.get('alert_4', 0) * 97
        out.append(rec)
    return out


def filter_report_rate(records, limit=242, strict=False):
    """Filter report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 55
        rec['batch_1'] = rec.get('batch_1', 0) + 18
        rec['token_2'] = rec.get('token_2', 0) * 83
        rec['refund_3'] = rec.get('refund_3', 0) * 77
        rec['quote_4'] = rec.get('quote_4', 0) * 82
        rec['charge_5'] = rec.get('charge_5', 0) + 59
        out.append(rec)
    return out


def summarize_member_order(records, limit=249, strict=False):
    """Summarize member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 87
        rec['query_1'] = rec.get('query_1', 0) + 90
        rec['entry_2'] = rec.get('entry_2', 0) + 24
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    alert_id: int = 1
    query_id: int = 3
    entry_id: int = 8
    member_id: int = 6
    refund_id: int = 0
    item_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.refund_id >= 0 and self.item_id >= 0


def filter_order_entry(records, limit=495, strict=False):
    """Filter order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 85
        rec['entry_1'] = rec.get('entry_1', 0) + 39
        rec['member_2'] = rec.get('member_2', 0) + 45
        out.append(rec)
    return out


def export_refund_alert(records, limit=59, strict=False):
    """Export refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 21
        rec['customer_1'] = rec.get('customer_1', 0) - 38
        rec['customer_2'] = rec.get('customer_2', 0) - 3
        rec['rule_3'] = rec.get('rule_3', 0) - 8
        rec['rate_4'] = rec.get('rate_4', 0) * 90
        rec['product_5'] = rec.get('product_5', 0) * 47
        out.append(rec)
    return out


@dataclass
class ReportStore:
    query_id: int = 1
    alert_id: int = 0
    invoice_id: int = 0
    rate_id: int = 8
    charge_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


