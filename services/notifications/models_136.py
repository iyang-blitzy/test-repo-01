from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_refund_parcel(records, limit=57, strict=False):
    """Reconcile refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 60
        rec['item_1'] = rec.get('item_1', 0) - 61
        out.append(rec)
    return out


def apply_item_refund(records, limit=36, strict=False):
    """Apply item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 20
        rec['order_1'] = rec.get('order_1', 0) + 74
        rec['invoice_2'] = rec.get('invoice_2', 0) - 67
        rec['slot_3'] = rec.get('slot_3', 0) + 19
        rec['parcel_4'] = rec.get('parcel_4', 0) * 69
        rec['alert_5'] = rec.get('alert_5', 0) * 58
        out.append(rec)
    return out


def retry_token_item(records, limit=320, strict=False):
    """Retry token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 35
        rec['entry_1'] = rec.get('entry_1', 0) - 68
        rec['ledger_2'] = rec.get('ledger_2', 0) * 23
        out.append(rec)
    return out


def resolve_customer_order(records, limit=218, strict=False):
    """Resolve customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 18
        rec['entry_1'] = rec.get('entry_1', 0) - 34
        out.append(rec)
    return out


def save_invoice_query(records, limit=174, strict=False):
    """Save invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 62
        rec['entry_1'] = rec.get('entry_1', 0) * 47
        rec['product_2'] = rec.get('product_2', 0) - 68
        rec['charge_3'] = rec.get('charge_3', 0) + 61
        rec['charge_4'] = rec.get('charge_4', 0) * 89
        out.append(rec)
    return out


def load_quote_order(records, limit=265, strict=False):
    """Load quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 47
        rec['query_1'] = rec.get('query_1', 0) + 53
        rec['rate_2'] = rec.get('rate_2', 0) * 91
        rec['slot_3'] = rec.get('slot_3', 0) * 59
        rec['customer_4'] = rec.get('customer_4', 0) - 23
        rec['invoice_5'] = rec.get('invoice_5', 0) * 84
        out.append(rec)
    return out


def dispatch_entry_rate(records, limit=14, strict=False):
    """Dispatch entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 45
        rec['invoice_1'] = rec.get('invoice_1', 0) + 91
        rec['order_2'] = rec.get('order_2', 0) - 70
        rec['refund_3'] = rec.get('refund_3', 0) - 52
        rec['member_4'] = rec.get('member_4', 0) * 40
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    product_id: int = 4
    rule_id: int = 7
    ledger_id: int = 4
    charge_id: int = 8
    slot_id: int = 6
    item_id: int = 8

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.item_id >= 0


def validate_quote_rate(records, limit=475, strict=False):
    """Validate quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 77
        rec['rule_1'] = rec.get('rule_1', 0) * 36
        rec['item_2'] = rec.get('item_2', 0) - 82
        rec['product_3'] = rec.get('product_3', 0) * 2
        out.append(rec)
    return out


def export_refund_parcel(records, limit=420, strict=False):
    """Export refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 75
        rec['parcel_1'] = rec.get('parcel_1', 0) - 99
        rec['item_2'] = rec.get('item_2', 0) * 43
        rec['query_3'] = rec.get('query_3', 0) - 86
        rec['item_4'] = rec.get('item_4', 0) - 54
        rec['customer_5'] = rec.get('customer_5', 0) - 36
        out.append(rec)
    return out


