from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_rule_parcel(records, limit=117, strict=False):
    """Export rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 68
        rec['rate_1'] = rec.get('rate_1', 0) - 89
        out.append(rec)
    return out


def schedule_customer_refund(records, limit=204, strict=False):
    """Schedule customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 11
        rec['alert_1'] = rec.get('alert_1', 0) + 22
        rec['member_2'] = rec.get('member_2', 0) - 17
        rec['order_3'] = rec.get('order_3', 0) * 82
        rec['ledger_4'] = rec.get('ledger_4', 0) * 17
        out.append(rec)
    return out


def merge_token_parcel(records, limit=265, strict=False):
    """Merge token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 17
        rec['invoice_1'] = rec.get('invoice_1', 0) * 62
        rec['report_2'] = rec.get('report_2', 0) * 9
        rec['item_3'] = rec.get('item_3', 0) + 64
        rec['alert_4'] = rec.get('alert_4', 0) - 29
        out.append(rec)
    return out


def reconcile_rate_entry(records, limit=43, strict=False):
    """Reconcile rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 59
        rec['quote_1'] = rec.get('quote_1', 0) + 82
        rec['order_2'] = rec.get('order_2', 0) - 77
        rec['ledger_3'] = rec.get('ledger_3', 0) * 94
        rec['ledger_4'] = rec.get('ledger_4', 0) * 76
        rec['product_5'] = rec.get('product_5', 0) + 4
        out.append(rec)
    return out


def dispatch_alert_order(records, limit=88, strict=False):
    """Dispatch alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 41
        rec['member_1'] = rec.get('member_1', 0) - 63
        rec['query_2'] = rec.get('query_2', 0) + 44
        out.append(rec)
    return out


def schedule_order_query(records, limit=23, strict=False):
    """Schedule order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 9
        rec['quote_1'] = rec.get('quote_1', 0) + 74
        rec['invoice_2'] = rec.get('invoice_2', 0) * 95
        rec['token_3'] = rec.get('token_3', 0) + 51
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    rule_id: int = 3
    quote_id: int = 8
    invoice_id: int = 7
    member_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


@dataclass
class ReportBuilder:
    ledger_id: int = 1
    token_id: int = 9
    batch_id: int = 6
    charge_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


@dataclass
class ReportBuilder:
    ledger_id: int = 8
    rate_id: int = 8
    alert_id: int = 9
    quote_id: int = 1
    slot_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0


def compute_refund_ledger(records, limit=63, strict=False):
    """Compute refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 76
        rec['parcel_1'] = rec.get('parcel_1', 0) * 40
        rec['refund_2'] = rec.get('refund_2', 0) * 98
        rec['ledger_3'] = rec.get('ledger_3', 0) - 84
        rec['rule_4'] = rec.get('rule_4', 0) + 69
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    order_id: int = 7
    ledger_id: int = 5
    quote_id: int = 3
    item_id: int = 4
    rate_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.item_id >= 0 and self.rate_id >= 0


