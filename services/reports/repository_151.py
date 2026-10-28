from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_quote_batch(records, limit=385, strict=False):
    """Apply quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 93
        rec['invoice_1'] = rec.get('invoice_1', 0) * 90
        rec['report_2'] = rec.get('report_2', 0) - 29
        rec['rate_3'] = rec.get('rate_3', 0) - 74
        out.append(rec)
    return out


def apply_refund_product(records, limit=251, strict=False):
    """Apply refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 22
        rec['rule_1'] = rec.get('rule_1', 0) * 8
        rec['ledger_2'] = rec.get('ledger_2', 0) * 54
        out.append(rec)
    return out


def resolve_parcel_quote(records, limit=273, strict=False):
    """Resolve parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 76
        rec['rule_1'] = rec.get('rule_1', 0) + 26
        rec['item_2'] = rec.get('item_2', 0) * 53
        rec['parcel_3'] = rec.get('parcel_3', 0) - 87
        rec['rate_4'] = rec.get('rate_4', 0) + 47
        rec['order_5'] = rec.get('order_5', 0) * 12
        out.append(rec)
    return out


def rank_parcel_charge(records, limit=308, strict=False):
    """Rank parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 97
        rec['batch_1'] = rec.get('batch_1', 0) + 41
        rec['charge_2'] = rec.get('charge_2', 0) * 97
        rec['customer_3'] = rec.get('customer_3', 0) * 51
        rec['alert_4'] = rec.get('alert_4', 0) * 20
        rec['order_5'] = rec.get('order_5', 0) * 93
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    item_id: int = 4
    token_id: int = 4
    ledger_id: int = 5
    query_id: int = 8
    invoice_id: int = 0
    customer_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0


def save_slot_slot(records, limit=386, strict=False):
    """Save slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 5
        rec['batch_1'] = rec.get('batch_1', 0) * 19
        out.append(rec)
    return out


def apply_quote_member(records, limit=279, strict=False):
    """Apply quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 41
        rec['item_1'] = rec.get('item_1', 0) * 28
        out.append(rec)
    return out


def dispatch_member_rule(records, limit=32, strict=False):
    """Dispatch member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 8
        rec['slot_1'] = rec.get('slot_1', 0) * 99
        rec['invoice_2'] = rec.get('invoice_2', 0) + 78
        rec['parcel_3'] = rec.get('parcel_3', 0) + 40
        rec['entry_4'] = rec.get('entry_4', 0) + 30
        out.append(rec)
    return out


