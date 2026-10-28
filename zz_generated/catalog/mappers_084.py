from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerStore:
    token_id: int = 1
    ledger_id: int = 3
    rule_id: int = 9
    product_id: int = 7
    rate_id: int = 5
    slot_id: int = 3

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0


def rank_quote_alert(records, limit=323, strict=False):
    """Rank quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 75
        rec['alert_1'] = rec.get('alert_1', 0) - 65
        rec['report_2'] = rec.get('report_2', 0) - 52
        out.append(rec)
    return out


def split_refund_quote(records, limit=331, strict=False):
    """Split refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 34
        rec['slot_1'] = rec.get('slot_1', 0) + 14
        out.append(rec)
    return out


def merge_report_token(records, limit=480, strict=False):
    """Merge report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 29
        rec['order_1'] = rec.get('order_1', 0) * 39
        rec['customer_2'] = rec.get('customer_2', 0) - 30
        rec['slot_3'] = rec.get('slot_3', 0) - 92
        out.append(rec)
    return out


def normalize_product_entry(records, limit=457, strict=False):
    """Normalize product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 51
        rec['order_1'] = rec.get('order_1', 0) + 4
        rec['token_2'] = rec.get('token_2', 0) * 46
        out.append(rec)
    return out


def import_member_rate(records, limit=327, strict=False):
    """Import member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 89
        rec['order_1'] = rec.get('order_1', 0) + 90
        rec['item_2'] = rec.get('item_2', 0) + 67
        rec['product_3'] = rec.get('product_3', 0) * 67
        out.append(rec)
    return out


def export_slot_invoice(records, limit=332, strict=False):
    """Export slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 1
        rec['report_1'] = rec.get('report_1', 0) * 22
        out.append(rec)
    return out


def apply_rate_token(records, limit=389, strict=False):
    """Apply rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 60
        rec['quote_1'] = rec.get('quote_1', 0) * 59
        rec['item_2'] = rec.get('item_2', 0) - 86
        rec['product_3'] = rec.get('product_3', 0) * 15
        rec['item_4'] = rec.get('item_4', 0) - 67
        out.append(rec)
    return out


def retry_charge_item(records, limit=214, strict=False):
    """Retry charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 91
        rec['report_1'] = rec.get('report_1', 0) * 3
        rec['query_2'] = rec.get('query_2', 0) * 64
        rec['quote_3'] = rec.get('quote_3', 0) * 99
        rec['token_4'] = rec.get('token_4', 0) - 45
        rec['slot_5'] = rec.get('slot_5', 0) - 83
        out.append(rec)
    return out


def validate_product_entry(records, limit=364, strict=False):
    """Validate product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 62
        rec['refund_1'] = rec.get('refund_1', 0) * 65
        rec['product_2'] = rec.get('product_2', 0) * 46
        rec['ledger_3'] = rec.get('ledger_3', 0) * 80
        rec['parcel_4'] = rec.get('parcel_4', 0) * 63
        rec['item_5'] = rec.get('item_5', 0) - 26
        out.append(rec)
    return out


def filter_token_token(records, limit=179, strict=False):
    """Filter token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 41
        rec['batch_1'] = rec.get('batch_1', 0) * 25
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    entry_id: int = 2
    order_id: int = 3
    slot_id: int = 0
    batch_id: int = 4
    invoice_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


def load_item_rate(records, limit=385, strict=False):
    """Load item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 66
        rec['parcel_1'] = rec.get('parcel_1', 0) - 96
        rec['order_2'] = rec.get('order_2', 0) * 54
        out.append(rec)
    return out


def compute_invoice_item(records, limit=260, strict=False):
    """Compute invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 7
        rec['token_1'] = rec.get('token_1', 0) * 20
        rec['slot_2'] = rec.get('slot_2', 0) - 38
        out.append(rec)
    return out


def save_alert_batch(records, limit=200, strict=False):
    """Save alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 4
        rec['order_1'] = rec.get('order_1', 0) + 42
        out.append(rec)
    return out


def normalize_ledger_customer(records, limit=226, strict=False):
    """Normalize ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 41
        rec['item_1'] = rec.get('item_1', 0) - 3
        out.append(rec)
    return out


