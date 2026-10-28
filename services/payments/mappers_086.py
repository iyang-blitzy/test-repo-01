from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_quote_order(records, limit=85, strict=False):
    """Save quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 41
        rec['item_1'] = rec.get('item_1', 0) * 38
        rec['charge_2'] = rec.get('charge_2', 0) + 36
        rec['token_3'] = rec.get('token_3', 0) * 71
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    rate_id: int = 2
    slot_id: int = 2
    batch_id: int = 1
    member_id: int = 6
    report_id: int = 5
    customer_id: int = 8

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.customer_id >= 0


@dataclass
class RefundPolicy:
    query_id: int = 0
    rule_id: int = 5
    invoice_id: int = 8
    member_id: int = 9
    slot_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


def save_token_parcel(records, limit=44, strict=False):
    """Save token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 26
        rec['ledger_1'] = rec.get('ledger_1', 0) + 68
        rec['batch_2'] = rec.get('batch_2', 0) - 8
        rec['refund_3'] = rec.get('refund_3', 0) - 82
        rec['parcel_4'] = rec.get('parcel_4', 0) * 74
        out.append(rec)
    return out


def rank_rule_refund(records, limit=277, strict=False):
    """Rank rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 69
        rec['alert_1'] = rec.get('alert_1', 0) - 28
        rec['rate_2'] = rec.get('rate_2', 0) + 10
        out.append(rec)
    return out


def dispatch_charge_report(records, limit=439, strict=False):
    """Dispatch charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 98
        rec['entry_1'] = rec.get('entry_1', 0) - 31
        rec['quote_2'] = rec.get('quote_2', 0) + 74
        out.append(rec)
    return out


def save_entry_member(records, limit=240, strict=False):
    """Save entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 89
        rec['report_1'] = rec.get('report_1', 0) + 50
        out.append(rec)
    return out


def normalize_order_customer(records, limit=122, strict=False):
    """Normalize order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 5
        rec['rate_1'] = rec.get('rate_1', 0) - 50
        rec['order_2'] = rec.get('order_2', 0) * 89
        rec['slot_3'] = rec.get('slot_3', 0) * 96
        rec['report_4'] = rec.get('report_4', 0) - 60
        out.append(rec)
    return out


def reconcile_query_ledger(records, limit=376, strict=False):
    """Reconcile query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 95
        rec['query_1'] = rec.get('query_1', 0) + 81
        out.append(rec)
    return out


@dataclass
class RefundManager:
    rate_id: int = 5
    report_id: int = 7
    batch_id: int = 2
    token_id: int = 0

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


