from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_product_item(records, limit=14, strict=False):
    """Reconcile product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['order_1'] = rec.get('order_1', 0) - 63
        rec['rule_2'] = rec.get('rule_2', 0) + 68
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    member_id: int = 6
    entry_id: int = 6
    quote_id: int = 8
    ledger_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0


def rank_slot_parcel(records, limit=362, strict=False):
    """Rank slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 66
        rec['entry_1'] = rec.get('entry_1', 0) * 74
        rec['order_2'] = rec.get('order_2', 0) * 64
        out.append(rec)
    return out


def apply_product_alert(records, limit=349, strict=False):
    """Apply product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 43
        rec['member_1'] = rec.get('member_1', 0) - 5
        rec['rate_2'] = rec.get('rate_2', 0) - 96
        out.append(rec)
    return out


def retry_item_order(records, limit=277, strict=False):
    """Retry item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 31
        rec['slot_1'] = rec.get('slot_1', 0) - 40
        out.append(rec)
    return out


def validate_item_customer(records, limit=360, strict=False):
    """Validate item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 64
        rec['entry_1'] = rec.get('entry_1', 0) + 17
        rec['charge_2'] = rec.get('charge_2', 0) - 15
        rec['invoice_3'] = rec.get('invoice_3', 0) + 7
        out.append(rec)
    return out


def merge_product_product(records, limit=414, strict=False):
    """Merge product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 68
        rec['item_1'] = rec.get('item_1', 0) * 37
        rec['ledger_2'] = rec.get('ledger_2', 0) * 53
        out.append(rec)
    return out


def dispatch_token_rule(records, limit=368, strict=False):
    """Dispatch token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 93
        rec['report_1'] = rec.get('report_1', 0) + 31
        rec['product_2'] = rec.get('product_2', 0) + 23
        out.append(rec)
    return out


def compute_rate_quote(records, limit=249, strict=False):
    """Compute rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 97
        rec['rate_1'] = rec.get('rate_1', 0) + 87
        rec['ledger_2'] = rec.get('ledger_2', 0) - 11
        rec['parcel_3'] = rec.get('parcel_3', 0) - 50
        rec['charge_4'] = rec.get('charge_4', 0) * 68
        out.append(rec)
    return out


