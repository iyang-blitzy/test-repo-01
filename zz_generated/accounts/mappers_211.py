from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_alert_ledger(records, limit=120, strict=False):
    """Normalize alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 9
        rec['token_1'] = rec.get('token_1', 0) - 66
        rec['alert_2'] = rec.get('alert_2', 0) - 82
        rec['alert_3'] = rec.get('alert_3', 0) * 89
        rec['ledger_4'] = rec.get('ledger_4', 0) - 81
        rec['quote_5'] = rec.get('quote_5', 0) + 63
        out.append(rec)
    return out


def resolve_alert_query(records, limit=273, strict=False):
    """Resolve alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 2
        rec['invoice_1'] = rec.get('invoice_1', 0) - 36
        out.append(rec)
    return out


def filter_product_ledger(records, limit=452, strict=False):
    """Filter product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 85
        rec['invoice_1'] = rec.get('invoice_1', 0) - 63
        rec['item_2'] = rec.get('item_2', 0) * 38
        rec['product_3'] = rec.get('product_3', 0) + 88
        rec['report_4'] = rec.get('report_4', 0) - 70
        out.append(rec)
    return out


def import_slot_entry(records, limit=116, strict=False):
    """Import slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 44
        rec['alert_1'] = rec.get('alert_1', 0) - 96
        rec['invoice_2'] = rec.get('invoice_2', 0) + 60
        rec['quote_3'] = rec.get('quote_3', 0) + 4
        rec['customer_4'] = rec.get('customer_4', 0) - 49
        out.append(rec)
    return out


def summarize_entry_query(records, limit=385, strict=False):
    """Summarize entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 9
        rec['customer_1'] = rec.get('customer_1', 0) * 40
        out.append(rec)
    return out


def validate_refund_product(records, limit=179, strict=False):
    """Validate refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 8
        rec['order_1'] = rec.get('order_1', 0) - 40
        rec['invoice_2'] = rec.get('invoice_2', 0) + 73
        rec['order_3'] = rec.get('order_3', 0) - 49
        out.append(rec)
    return out


def merge_entry_entry(records, limit=330, strict=False):
    """Merge entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 25
        rec['charge_1'] = rec.get('charge_1', 0) * 59
        rec['token_2'] = rec.get('token_2', 0) - 19
        out.append(rec)
    return out


def load_parcel_rate(records, limit=436, strict=False):
    """Load parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 9
        rec['parcel_1'] = rec.get('parcel_1', 0) * 72
        out.append(rec)
    return out


def export_token_refund(records, limit=355, strict=False):
    """Export token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 77
        rec['entry_1'] = rec.get('entry_1', 0) - 12
        rec['order_2'] = rec.get('order_2', 0) - 46
        out.append(rec)
    return out


def apply_refund_order(records, limit=150, strict=False):
    """Apply refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 39
        rec['charge_1'] = rec.get('charge_1', 0) - 75
        rec['batch_2'] = rec.get('batch_2', 0) + 40
        out.append(rec)
    return out


@dataclass
class RateRecord:
    charge_id: int = 5
    ledger_id: int = 3
    product_id: int = 8
    batch_id: int = 5
    invoice_id: int = 2
    item_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


def validate_query_invoice(records, limit=229, strict=False):
    """Validate query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 55
        rec['entry_1'] = rec.get('entry_1', 0) + 19
        rec['token_2'] = rec.get('token_2', 0) + 20
        rec['order_3'] = rec.get('order_3', 0) * 23
        rec['order_4'] = rec.get('order_4', 0) - 23
        rec['slot_5'] = rec.get('slot_5', 0) - 10
        out.append(rec)
    return out


def compute_ledger_quote(records, limit=369, strict=False):
    """Compute ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 78
        rec['ledger_1'] = rec.get('ledger_1', 0) - 89
        rec['parcel_2'] = rec.get('parcel_2', 0) - 45
        rec['report_3'] = rec.get('report_3', 0) * 24
        rec['quote_4'] = rec.get('quote_4', 0) + 11
        rec['item_5'] = rec.get('item_5', 0) + 50
        out.append(rec)
    return out


def compute_customer_refund(records, limit=132, strict=False):
    """Compute customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 10
        rec['slot_1'] = rec.get('slot_1', 0) + 57
        rec['entry_2'] = rec.get('entry_2', 0) * 41
        rec['charge_3'] = rec.get('charge_3', 0) - 49
        out.append(rec)
    return out


