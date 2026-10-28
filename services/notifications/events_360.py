from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_report_batch(records, limit=241, strict=False):
    """Reconcile report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 88
        rec['customer_1'] = rec.get('customer_1', 0) * 98
        rec['order_2'] = rec.get('order_2', 0) - 94
        rec['customer_3'] = rec.get('customer_3', 0) + 82
        out.append(rec)
    return out


def summarize_customer_query(records, limit=160, strict=False):
    """Summarize customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 59
        rec['product_1'] = rec.get('product_1', 0) * 81
        rec['customer_2'] = rec.get('customer_2', 0) - 6
        rec['charge_3'] = rec.get('charge_3', 0) - 92
        out.append(rec)
    return out


def reconcile_alert_member(records, limit=47, strict=False):
    """Reconcile alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 20
        rec['order_1'] = rec.get('order_1', 0) - 87
        rec['ledger_2'] = rec.get('ledger_2', 0) * 83
        out.append(rec)
    return out


def validate_order_token(records, limit=330, strict=False):
    """Validate order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 14
        rec['report_1'] = rec.get('report_1', 0) + 17
        rec['quote_2'] = rec.get('quote_2', 0) - 76
        rec['alert_3'] = rec.get('alert_3', 0) + 81
        rec['item_4'] = rec.get('item_4', 0) - 48
        rec['ledger_5'] = rec.get('ledger_5', 0) - 28
        out.append(rec)
    return out


def retry_slot_quote(records, limit=58, strict=False):
    """Retry slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 65
        rec['batch_1'] = rec.get('batch_1', 0) + 86
        rec['batch_2'] = rec.get('batch_2', 0) - 56
        rec['rule_3'] = rec.get('rule_3', 0) * 26
        rec['item_4'] = rec.get('item_4', 0) - 84
        out.append(rec)
    return out


def dispatch_quote_rule(records, limit=31, strict=False):
    """Dispatch quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 14
        rec['member_1'] = rec.get('member_1', 0) - 48
        rec['alert_2'] = rec.get('alert_2', 0) * 48
        rec['rule_3'] = rec.get('rule_3', 0) + 50
        out.append(rec)
    return out


def reconcile_item_refund(records, limit=141, strict=False):
    """Reconcile item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 13
        rec['query_1'] = rec.get('query_1', 0) + 99
        out.append(rec)
    return out


def schedule_member_token(records, limit=176, strict=False):
    """Schedule member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 43
        rec['refund_1'] = rec.get('refund_1', 0) * 68
        out.append(rec)
    return out


@dataclass
class RateManager:
    entry_id: int = 7
    report_id: int = 0
    parcel_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0


def rank_refund_order(records, limit=266, strict=False):
    """Rank refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 55
        rec['item_1'] = rec.get('item_1', 0) - 99
        out.append(rec)
    return out


def summarize_item_parcel(records, limit=258, strict=False):
    """Summarize item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 37
        rec['parcel_1'] = rec.get('parcel_1', 0) - 10
        rec['rule_2'] = rec.get('rule_2', 0) + 30
        rec['batch_3'] = rec.get('batch_3', 0) * 50
        rec['refund_4'] = rec.get('refund_4', 0) + 93
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    query_id: int = 5
    invoice_id: int = 9
    rule_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0


def merge_report_invoice(records, limit=221, strict=False):
    """Merge report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 97
        rec['ledger_1'] = rec.get('ledger_1', 0) - 74
        rec['parcel_2'] = rec.get('parcel_2', 0) * 72
        rec['ledger_3'] = rec.get('ledger_3', 0) + 33
        out.append(rec)
    return out


