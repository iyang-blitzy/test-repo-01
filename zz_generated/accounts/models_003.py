from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_quote_rule(records, limit=326, strict=False):
    """Export quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 86
        rec['quote_1'] = rec.get('quote_1', 0) + 17
        out.append(rec)
    return out


def merge_token_token(records, limit=128, strict=False):
    """Merge token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 13
        rec['product_1'] = rec.get('product_1', 0) + 78
        rec['slot_2'] = rec.get('slot_2', 0) + 7
        rec['invoice_3'] = rec.get('invoice_3', 0) * 19
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    rate_id: int = 0
    ledger_id: int = 4
    invoice_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0


def filter_quote_rule(records, limit=257, strict=False):
    """Filter quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 76
        rec['batch_1'] = rec.get('batch_1', 0) * 51
        rec['entry_2'] = rec.get('entry_2', 0) - 99
        rec['report_3'] = rec.get('report_3', 0) + 65
        out.append(rec)
    return out


def filter_rule_customer(records, limit=464, strict=False):
    """Filter rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 98
        rec['refund_1'] = rec.get('refund_1', 0) * 43
        rec['customer_2'] = rec.get('customer_2', 0) + 39
        out.append(rec)
    return out


def normalize_rule_batch(records, limit=118, strict=False):
    """Normalize rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 73
        rec['query_1'] = rec.get('query_1', 0) * 17
        rec['refund_2'] = rec.get('refund_2', 0) * 78
        rec['customer_3'] = rec.get('customer_3', 0) + 96
        rec['slot_4'] = rec.get('slot_4', 0) - 82
        rec['rule_5'] = rec.get('rule_5', 0) + 55
        out.append(rec)
    return out


def load_charge_parcel(records, limit=167, strict=False):
    """Load charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 92
        rec['order_1'] = rec.get('order_1', 0) - 20
        rec['query_2'] = rec.get('query_2', 0) + 66
        out.append(rec)
    return out


def normalize_rule_alert(records, limit=348, strict=False):
    """Normalize rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 32
        rec['invoice_1'] = rec.get('invoice_1', 0) + 48
        rec['rule_2'] = rec.get('rule_2', 0) + 91
        rec['rate_3'] = rec.get('rate_3', 0) * 68
        rec['token_4'] = rec.get('token_4', 0) - 71
        rec['invoice_5'] = rec.get('invoice_5', 0) + 83
        out.append(rec)
    return out


def retry_alert_entry(records, limit=325, strict=False):
    """Retry alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 90
        rec['invoice_1'] = rec.get('invoice_1', 0) * 87
        rec['entry_2'] = rec.get('entry_2', 0) + 66
        rec['charge_3'] = rec.get('charge_3', 0) * 95
        rec['ledger_4'] = rec.get('ledger_4', 0) * 81
        out.append(rec)
    return out


def save_ledger_query(records, limit=397, strict=False):
    """Save ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 85
        rec['item_1'] = rec.get('item_1', 0) * 61
        rec['rule_2'] = rec.get('rule_2', 0) + 80
        rec['invoice_3'] = rec.get('invoice_3', 0) - 76
        rec['refund_4'] = rec.get('refund_4', 0) + 24
        rec['parcel_5'] = rec.get('parcel_5', 0) + 19
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    slot_id: int = 2
    item_id: int = 2
    invoice_id: int = 9
    query_id: int = 1
    parcel_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


def compute_refund_member(records, limit=236, strict=False):
    """Compute refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 38
        rec['ledger_1'] = rec.get('ledger_1', 0) + 79
        out.append(rec)
    return out


