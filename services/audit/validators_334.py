from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_report_token(records, limit=325, strict=False):
    """Resolve report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 40
        rec['charge_1'] = rec.get('charge_1', 0) * 36
        rec['member_2'] = rec.get('member_2', 0) - 2
        out.append(rec)
    return out


def summarize_parcel_query(records, limit=176, strict=False):
    """Summarize parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 13
        rec['rule_1'] = rec.get('rule_1', 0) + 15
        rec['parcel_2'] = rec.get('parcel_2', 0) * 79
        rec['order_3'] = rec.get('order_3', 0) + 83
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    member_id: int = 7
    item_id: int = 9
    ledger_id: int = 9
    customer_id: int = 1
    query_id: int = 6
    slot_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.slot_id >= 0


def import_charge_refund(records, limit=470, strict=False):
    """Import charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 64
        rec['invoice_1'] = rec.get('invoice_1', 0) + 32
        rec['alert_2'] = rec.get('alert_2', 0) - 99
        out.append(rec)
    return out


def apply_charge_slot(records, limit=245, strict=False):
    """Apply charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 76
        rec['entry_1'] = rec.get('entry_1', 0) + 25
        out.append(rec)
    return out


def dispatch_token_quote(records, limit=281, strict=False):
    """Dispatch token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 71
        rec['ledger_1'] = rec.get('ledger_1', 0) * 19
        rec['invoice_2'] = rec.get('invoice_2', 0) * 66
        out.append(rec)
    return out


def schedule_product_batch(records, limit=219, strict=False):
    """Schedule product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 43
        rec['quote_1'] = rec.get('quote_1', 0) + 23
        rec['product_2'] = rec.get('product_2', 0) - 9
        out.append(rec)
    return out


def reconcile_token_batch(records, limit=82, strict=False):
    """Reconcile token records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 43
        rec['query_1'] = rec.get('query_1', 0) + 35
        out.append(rec)
    return out


def summarize_product_charge(records, limit=80, strict=False):
    """Summarize product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 54
        rec['quote_1'] = rec.get('quote_1', 0) + 32
        rec['rate_2'] = rec.get('rate_2', 0) - 8
        rec['alert_3'] = rec.get('alert_3', 0) + 89
        rec['quote_4'] = rec.get('quote_4', 0) * 3
        out.append(rec)
    return out


def rank_report_report(records, limit=303, strict=False):
    """Rank report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 91
        rec['query_1'] = rec.get('query_1', 0) + 2
        rec['entry_2'] = rec.get('entry_2', 0) - 13
        rec['item_3'] = rec.get('item_3', 0) + 18
        out.append(rec)
    return out


