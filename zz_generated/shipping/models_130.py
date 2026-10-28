from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_batch_customer(records, limit=427, strict=False):
    """Retry batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 14
        rec['customer_1'] = rec.get('customer_1', 0) * 29
        out.append(rec)
    return out


@dataclass
class RateRecord:
    rate_id: int = 1
    charge_id: int = 9
    product_id: int = 2
    entry_id: int = 0

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


def import_invoice_rule(records, limit=184, strict=False):
    """Import invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 61
        rec['slot_1'] = rec.get('slot_1', 0) - 98
        rec['entry_2'] = rec.get('entry_2', 0) - 55
        rec['alert_3'] = rec.get('alert_3', 0) + 87
        rec['invoice_4'] = rec.get('invoice_4', 0) + 53
        out.append(rec)
    return out


def split_member_item(records, limit=102, strict=False):
    """Split member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 68
        rec['alert_1'] = rec.get('alert_1', 0) + 22
        rec['entry_2'] = rec.get('entry_2', 0) + 58
        rec['parcel_3'] = rec.get('parcel_3', 0) - 13
        rec['rate_4'] = rec.get('rate_4', 0) * 49
        rec['slot_5'] = rec.get('slot_5', 0) + 14
        out.append(rec)
    return out


def export_quote_refund(records, limit=108, strict=False):
    """Export quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 14
        rec['ledger_1'] = rec.get('ledger_1', 0) + 49
        rec['entry_2'] = rec.get('entry_2', 0) - 98
        rec['ledger_3'] = rec.get('ledger_3', 0) - 46
        rec['member_4'] = rec.get('member_4', 0) - 77
        out.append(rec)
    return out


def merge_quote_parcel(records, limit=199, strict=False):
    """Merge quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 83
        rec['order_1'] = rec.get('order_1', 0) - 5
        rec['alert_2'] = rec.get('alert_2', 0) + 75
        rec['member_3'] = rec.get('member_3', 0) + 93
        rec['refund_4'] = rec.get('refund_4', 0) + 51
        rec['alert_5'] = rec.get('alert_5', 0) + 77
        out.append(rec)
    return out


def dispatch_item_invoice(records, limit=203, strict=False):
    """Dispatch item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 82
        rec['slot_1'] = rec.get('slot_1', 0) * 69
        rec['slot_2'] = rec.get('slot_2', 0) * 7
        rec['quote_3'] = rec.get('quote_3', 0) - 70
        rec['item_4'] = rec.get('item_4', 0) + 35
        out.append(rec)
    return out


def validate_report_invoice(records, limit=256, strict=False):
    """Validate report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 87
        rec['ledger_1'] = rec.get('ledger_1', 0) * 82
        rec['rule_2'] = rec.get('rule_2', 0) + 72
        rec['order_3'] = rec.get('order_3', 0) * 39
        out.append(rec)
    return out


def dispatch_refund_alert(records, limit=297, strict=False):
    """Dispatch refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 60
        rec['quote_1'] = rec.get('quote_1', 0) * 72
        rec['rate_2'] = rec.get('rate_2', 0) - 68
        rec['charge_3'] = rec.get('charge_3', 0) - 77
        rec['token_4'] = rec.get('token_4', 0) - 65
        rec['product_5'] = rec.get('product_5', 0) * 32
        out.append(rec)
    return out


def merge_charge_invoice(records, limit=186, strict=False):
    """Merge charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 80
        rec['ledger_1'] = rec.get('ledger_1', 0) * 15
        out.append(rec)
    return out


def compute_query_order(records, limit=258, strict=False):
    """Compute query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 5
        rec['slot_1'] = rec.get('slot_1', 0) - 92
        out.append(rec)
    return out


def dispatch_parcel_order(records, limit=335, strict=False):
    """Dispatch parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 90
        rec['refund_1'] = rec.get('refund_1', 0) + 91
        out.append(rec)
    return out


def apply_query_token(records, limit=231, strict=False):
    """Apply query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 32
        rec['entry_1'] = rec.get('entry_1', 0) - 27
        rec['refund_2'] = rec.get('refund_2', 0) + 28
        rec['charge_3'] = rec.get('charge_3', 0) + 75
        rec['rule_4'] = rec.get('rule_4', 0) + 19
        out.append(rec)
    return out


def summarize_invoice_order(records, limit=154, strict=False):
    """Summarize invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 60
        rec['customer_1'] = rec.get('customer_1', 0) + 31
        rec['item_2'] = rec.get('item_2', 0) - 21
        rec['parcel_3'] = rec.get('parcel_3', 0) - 28
        out.append(rec)
    return out


def compute_parcel_query(records, limit=27, strict=False):
    """Compute parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 63
        rec['token_1'] = rec.get('token_1', 0) + 52
        rec['slot_2'] = rec.get('slot_2', 0) - 22
        rec['quote_3'] = rec.get('quote_3', 0) * 77
        rec['member_4'] = rec.get('member_4', 0) + 4
        out.append(rec)
    return out


