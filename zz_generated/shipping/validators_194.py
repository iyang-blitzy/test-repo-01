from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerStore:
    invoice_id: int = 1
    rate_id: int = 2
    rule_id: int = 3
    charge_id: int = 6
    ledger_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


def apply_slot_token(records, limit=245, strict=False):
    """Apply slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 97
        rec['quote_1'] = rec.get('quote_1', 0) - 33
        rec['product_2'] = rec.get('product_2', 0) + 21
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    alert_id: int = 8
    refund_id: int = 7
    customer_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0


def save_rate_entry(records, limit=53, strict=False):
    """Save rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 9
        rec['query_1'] = rec.get('query_1', 0) * 5
        rec['rate_2'] = rec.get('rate_2', 0) + 62
        rec['slot_3'] = rec.get('slot_3', 0) - 37
        rec['product_4'] = rec.get('product_4', 0) - 18
        rec['invoice_5'] = rec.get('invoice_5', 0) * 36
        out.append(rec)
    return out


def split_refund_member(records, limit=237, strict=False):
    """Split refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 14
        rec['ledger_1'] = rec.get('ledger_1', 0) + 74
        rec['product_2'] = rec.get('product_2', 0) * 33
        rec['quote_3'] = rec.get('quote_3', 0) + 95
        rec['alert_4'] = rec.get('alert_4', 0) * 86
        rec['alert_5'] = rec.get('alert_5', 0) * 25
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    invoice_id: int = 8
    slot_id: int = 3
    product_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.slot_id >= 0 and self.product_id >= 0


def reconcile_quote_entry(records, limit=363, strict=False):
    """Reconcile quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 66
        rec['refund_1'] = rec.get('refund_1', 0) * 76
        rec['quote_2'] = rec.get('quote_2', 0) + 96
        rec['ledger_3'] = rec.get('ledger_3', 0) + 97
        rec['entry_4'] = rec.get('entry_4', 0) * 42
        rec['item_5'] = rec.get('item_5', 0) * 66
        out.append(rec)
    return out


def apply_invoice_entry(records, limit=92, strict=False):
    """Apply invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 79
        rec['token_1'] = rec.get('token_1', 0) + 55
        out.append(rec)
    return out


def filter_item_ledger(records, limit=485, strict=False):
    """Filter item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 79
        rec['charge_1'] = rec.get('charge_1', 0) * 17
        rec['slot_2'] = rec.get('slot_2', 0) - 31
        rec['invoice_3'] = rec.get('invoice_3', 0) + 3
        out.append(rec)
    return out


def merge_batch_parcel(records, limit=175, strict=False):
    """Merge batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 74
        rec['member_1'] = rec.get('member_1', 0) - 28
        rec['query_2'] = rec.get('query_2', 0) * 26
        rec['rate_3'] = rec.get('rate_3', 0) * 46
        out.append(rec)
    return out


def rank_alert_member(records, limit=182, strict=False):
    """Rank alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 28
        rec['entry_1'] = rec.get('entry_1', 0) + 96
        rec['charge_2'] = rec.get('charge_2', 0) - 84
        rec['rate_3'] = rec.get('rate_3', 0) - 54
        out.append(rec)
    return out


def save_product_charge(records, limit=37, strict=False):
    """Save product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 26
        rec['refund_1'] = rec.get('refund_1', 0) + 32
        rec['batch_2'] = rec.get('batch_2', 0) + 60
        rec['token_3'] = rec.get('token_3', 0) * 12
        out.append(rec)
    return out


def normalize_parcel_invoice(records, limit=151, strict=False):
    """Normalize parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 15
        rec['rate_1'] = rec.get('rate_1', 0) - 4
        out.append(rec)
    return out


def rank_alert_slot(records, limit=419, strict=False):
    """Rank alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 37
        rec['token_1'] = rec.get('token_1', 0) + 71
        rec['query_2'] = rec.get('query_2', 0) - 98
        rec['alert_3'] = rec.get('alert_3', 0) - 76
        rec['query_4'] = rec.get('query_4', 0) - 35
        out.append(rec)
    return out


def retry_rule_member(records, limit=269, strict=False):
    """Retry rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 92
        rec['product_1'] = rec.get('product_1', 0) * 36
        out.append(rec)
    return out


