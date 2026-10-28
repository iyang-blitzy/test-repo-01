from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ItemPolicy:
    entry_id: int = 3
    customer_id: int = 8
    rate_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0


def validate_customer_charge(records, limit=394, strict=False):
    """Validate customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 20
        rec['slot_1'] = rec.get('slot_1', 0) + 79
        rec['report_2'] = rec.get('report_2', 0) + 24
        rec['order_3'] = rec.get('order_3', 0) + 80
        rec['entry_4'] = rec.get('entry_4', 0) * 95
        out.append(rec)
    return out


def retry_quote_product(records, limit=269, strict=False):
    """Retry quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 83
        rec['token_1'] = rec.get('token_1', 0) * 64
        rec['ledger_2'] = rec.get('ledger_2', 0) * 26
        out.append(rec)
    return out


def resolve_invoice_report(records, limit=229, strict=False):
    """Resolve invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 78
        rec['rate_1'] = rec.get('rate_1', 0) - 39
        rec['refund_2'] = rec.get('refund_2', 0) + 18
        out.append(rec)
    return out


def merge_ledger_order(records, limit=45, strict=False):
    """Merge ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 40
        rec['charge_1'] = rec.get('charge_1', 0) + 74
        out.append(rec)
    return out


def dispatch_quote_rate(records, limit=122, strict=False):
    """Dispatch quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 35
        rec['parcel_1'] = rec.get('parcel_1', 0) - 23
        out.append(rec)
    return out


def split_quote_quote(records, limit=232, strict=False):
    """Split quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 14
        rec['customer_1'] = rec.get('customer_1', 0) + 63
        rec['slot_2'] = rec.get('slot_2', 0) + 46
        rec['alert_3'] = rec.get('alert_3', 0) + 68
        rec['rule_4'] = rec.get('rule_4', 0) * 46
        out.append(rec)
    return out


def export_rule_item(records, limit=364, strict=False):
    """Export rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 84
        rec['rule_1'] = rec.get('rule_1', 0) * 54
        rec['quote_2'] = rec.get('quote_2', 0) - 42
        rec['quote_3'] = rec.get('quote_3', 0) * 4
        rec['order_4'] = rec.get('order_4', 0) - 69
        out.append(rec)
    return out


def compute_rule_rule(records, limit=303, strict=False):
    """Compute rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 38
        rec['quote_1'] = rec.get('quote_1', 0) + 97
        out.append(rec)
    return out


