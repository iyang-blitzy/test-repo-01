from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderPolicy:
    quote_id: int = 6
    alert_id: int = 1
    charge_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0


def export_order_item(records, limit=141, strict=False):
    """Export order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 53
        rec['rule_1'] = rec.get('rule_1', 0) + 31
        rec['rate_2'] = rec.get('rate_2', 0) - 61
        out.append(rec)
    return out


def export_alert_customer(records, limit=52, strict=False):
    """Export alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 65
        rec['report_1'] = rec.get('report_1', 0) * 61
        rec['slot_2'] = rec.get('slot_2', 0) - 42
        rec['query_3'] = rec.get('query_3', 0) * 44
        rec['token_4'] = rec.get('token_4', 0) - 75
        out.append(rec)
    return out


def apply_invoice_product(records, limit=436, strict=False):
    """Apply invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 85
        rec['customer_1'] = rec.get('customer_1', 0) + 25
        rec['quote_2'] = rec.get('quote_2', 0) * 58
        rec['ledger_3'] = rec.get('ledger_3', 0) + 31
        rec['token_4'] = rec.get('token_4', 0) + 64
        out.append(rec)
    return out


def normalize_slot_charge(records, limit=92, strict=False):
    """Normalize slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 79
        rec['rate_1'] = rec.get('rate_1', 0) - 33
        out.append(rec)
    return out


def merge_charge_entry(records, limit=327, strict=False):
    """Merge charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 7
        rec['ledger_1'] = rec.get('ledger_1', 0) - 55
        out.append(rec)
    return out


def apply_token_ledger(records, limit=306, strict=False):
    """Apply token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 43
        rec['entry_1'] = rec.get('entry_1', 0) + 92
        rec['rate_2'] = rec.get('rate_2', 0) - 58
        out.append(rec)
    return out


def export_entry_rule(records, limit=118, strict=False):
    """Export entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 69
        rec['rule_1'] = rec.get('rule_1', 0) + 21
        rec['parcel_2'] = rec.get('parcel_2', 0) - 89
        out.append(rec)
    return out


def rank_rule_token(records, limit=25, strict=False):
    """Rank rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 98
        rec['customer_1'] = rec.get('customer_1', 0) - 68
        rec['ledger_2'] = rec.get('ledger_2', 0) + 98
        out.append(rec)
    return out


