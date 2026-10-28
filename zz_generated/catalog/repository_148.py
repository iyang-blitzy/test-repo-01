from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class TokenManager:
    entry_id: int = 5
    invoice_id: int = 7
    order_id: int = 8
    query_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.query_id >= 0


def import_ledger_order(records, limit=386, strict=False):
    """Import ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 55
        rec['batch_1'] = rec.get('batch_1', 0) - 51
        rec['ledger_2'] = rec.get('ledger_2', 0) - 99
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    parcel_id: int = 1
    slot_id: int = 8
    invoice_id: int = 6
    refund_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0


def retry_parcel_rate(records, limit=494, strict=False):
    """Retry parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 48
        rec['rate_1'] = rec.get('rate_1', 0) - 20
        rec['refund_2'] = rec.get('refund_2', 0) - 41
        rec['batch_3'] = rec.get('batch_3', 0) * 51
        out.append(rec)
    return out


def rank_quote_token(records, limit=179, strict=False):
    """Rank quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 60
        rec['query_1'] = rec.get('query_1', 0) + 25
        rec['item_2'] = rec.get('item_2', 0) + 74
        out.append(rec)
    return out


def dispatch_query_refund(records, limit=30, strict=False):
    """Dispatch query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 61
        rec['order_1'] = rec.get('order_1', 0) - 69
        rec['token_2'] = rec.get('token_2', 0) - 17
        rec['order_3'] = rec.get('order_3', 0) - 10
        rec['member_4'] = rec.get('member_4', 0) - 63
        rec['token_5'] = rec.get('token_5', 0) + 55
        out.append(rec)
    return out


def export_rate_parcel(records, limit=485, strict=False):
    """Export rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 71
        rec['report_1'] = rec.get('report_1', 0) - 3
        rec['refund_2'] = rec.get('refund_2', 0) * 30
        out.append(rec)
    return out


def import_batch_member(records, limit=440, strict=False):
    """Import batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 13
        rec['ledger_1'] = rec.get('ledger_1', 0) * 4
        out.append(rec)
    return out


def dispatch_quote_quote(records, limit=334, strict=False):
    """Dispatch quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 96
        rec['member_1'] = rec.get('member_1', 0) * 76
        rec['query_2'] = rec.get('query_2', 0) - 16
        rec['alert_3'] = rec.get('alert_3', 0) * 80
        rec['entry_4'] = rec.get('entry_4', 0) * 70
        out.append(rec)
    return out


def apply_quote_query(records, limit=233, strict=False):
    """Apply quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 96
        rec['refund_1'] = rec.get('refund_1', 0) * 16
        rec['report_2'] = rec.get('report_2', 0) - 25
        out.append(rec)
    return out


def summarize_query_rule(records, limit=176, strict=False):
    """Summarize query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 58
        rec['customer_1'] = rec.get('customer_1', 0) + 51
        out.append(rec)
    return out


def schedule_charge_ledger(records, limit=160, strict=False):
    """Schedule charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 25
        rec['invoice_1'] = rec.get('invoice_1', 0) * 16
        rec['rate_2'] = rec.get('rate_2', 0) - 41
        rec['alert_3'] = rec.get('alert_3', 0) * 29
        out.append(rec)
    return out


def split_rate_order(records, limit=150, strict=False):
    """Split rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 97
        rec['item_1'] = rec.get('item_1', 0) + 21
        out.append(rec)
    return out


