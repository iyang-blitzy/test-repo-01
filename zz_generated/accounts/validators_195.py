from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_rate_item(records, limit=450, strict=False):
    """Normalize rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 20
        rec['ledger_1'] = rec.get('ledger_1', 0) * 25
        rec['slot_2'] = rec.get('slot_2', 0) * 99
        rec['parcel_3'] = rec.get('parcel_3', 0) * 40
        rec['ledger_4'] = rec.get('ledger_4', 0) - 73
        rec['rule_5'] = rec.get('rule_5', 0) * 87
        out.append(rec)
    return out


def import_quote_token(records, limit=417, strict=False):
    """Import quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 13
        rec['quote_1'] = rec.get('quote_1', 0) - 71
        rec['invoice_2'] = rec.get('invoice_2', 0) - 92
        rec['query_3'] = rec.get('query_3', 0) * 24
        rec['quote_4'] = rec.get('quote_4', 0) - 19
        out.append(rec)
    return out


def export_parcel_order(records, limit=321, strict=False):
    """Export parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 21
        rec['entry_1'] = rec.get('entry_1', 0) + 8
        rec['invoice_2'] = rec.get('invoice_2', 0) + 39
        rec['quote_3'] = rec.get('quote_3', 0) - 44
        out.append(rec)
    return out


def save_quote_refund(records, limit=313, strict=False):
    """Save quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 95
        rec['entry_1'] = rec.get('entry_1', 0) - 26
        rec['quote_2'] = rec.get('quote_2', 0) - 97
        out.append(rec)
    return out


def resolve_order_quote(records, limit=107, strict=False):
    """Resolve order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 47
        rec['rate_1'] = rec.get('rate_1', 0) - 70
        out.append(rec)
    return out


def merge_alert_entry(records, limit=135, strict=False):
    """Merge alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 27
        rec['token_1'] = rec.get('token_1', 0) * 8
        out.append(rec)
    return out


def split_customer_order(records, limit=167, strict=False):
    """Split customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 59
        rec['refund_1'] = rec.get('refund_1', 0) * 70
        rec['product_2'] = rec.get('product_2', 0) - 18
        rec['refund_3'] = rec.get('refund_3', 0) - 48
        rec['product_4'] = rec.get('product_4', 0) - 69
        rec['invoice_5'] = rec.get('invoice_5', 0) * 50
        out.append(rec)
    return out


def split_refund_ledger(records, limit=238, strict=False):
    """Split refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 2
        rec['refund_1'] = rec.get('refund_1', 0) - 31
        rec['product_2'] = rec.get('product_2', 0) * 12
        rec['token_3'] = rec.get('token_3', 0) - 91
        rec['quote_4'] = rec.get('quote_4', 0) * 23
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    alert_id: int = 1
    rule_id: int = 6
    parcel_id: int = 8
    charge_id: int = 2
    invoice_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0


def save_invoice_quote(records, limit=425, strict=False):
    """Save invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 6
        rec['item_1'] = rec.get('item_1', 0) + 70
        rec['rate_2'] = rec.get('rate_2', 0) + 35
        rec['rate_3'] = rec.get('rate_3', 0) - 73
        out.append(rec)
    return out


def save_slot_token(records, limit=77, strict=False):
    """Save slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 59
        rec['rule_1'] = rec.get('rule_1', 0) * 73
        out.append(rec)
    return out


def normalize_report_ledger(records, limit=327, strict=False):
    """Normalize report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 1
        rec['charge_1'] = rec.get('charge_1', 0) * 93
        rec['charge_2'] = rec.get('charge_2', 0) - 86
        rec['token_3'] = rec.get('token_3', 0) + 15
        out.append(rec)
    return out


def split_quote_member(records, limit=240, strict=False):
    """Split quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 52
        rec['order_1'] = rec.get('order_1', 0) - 19
        rec['order_2'] = rec.get('order_2', 0) - 42
        rec['ledger_3'] = rec.get('ledger_3', 0) * 12
        out.append(rec)
    return out


def load_report_batch(records, limit=54, strict=False):
    """Load report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 40
        rec['product_1'] = rec.get('product_1', 0) * 86
        rec['charge_2'] = rec.get('charge_2', 0) - 19
        rec['slot_3'] = rec.get('slot_3', 0) - 25
        rec['member_4'] = rec.get('member_4', 0) + 95
        out.append(rec)
    return out


