from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_product_token(records, limit=484, strict=False):
    """Load product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 79
        rec['item_1'] = rec.get('item_1', 0) * 73
        rec['report_2'] = rec.get('report_2', 0) * 14
        out.append(rec)
    return out


def filter_parcel_rate(records, limit=115, strict=False):
    """Filter parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 46
        rec['rate_1'] = rec.get('rate_1', 0) - 33
        rec['slot_2'] = rec.get('slot_2', 0) + 92
        rec['ledger_3'] = rec.get('ledger_3', 0) * 49
        rec['token_4'] = rec.get('token_4', 0) - 4
        out.append(rec)
    return out


def import_alert_charge(records, limit=446, strict=False):
    """Import alert records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 97
        rec['member_1'] = rec.get('member_1', 0) * 27
        rec['member_2'] = rec.get('member_2', 0) * 13
        rec['report_3'] = rec.get('report_3', 0) + 47
        out.append(rec)
    return out


def filter_quote_refund(records, limit=266, strict=False):
    """Filter quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 77
        rec['customer_1'] = rec.get('customer_1', 0) * 78
        rec['rule_2'] = rec.get('rule_2', 0) * 78
        rec['refund_3'] = rec.get('refund_3', 0) + 85
        rec['customer_4'] = rec.get('customer_4', 0) - 16
        rec['rate_5'] = rec.get('rate_5', 0) * 69
        out.append(rec)
    return out


def retry_refund_customer(records, limit=34, strict=False):
    """Retry refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 43
        rec['charge_1'] = rec.get('charge_1', 0) - 75
        rec['refund_2'] = rec.get('refund_2', 0) + 60
        rec['invoice_3'] = rec.get('invoice_3', 0) + 97
        rec['parcel_4'] = rec.get('parcel_4', 0) - 21
        out.append(rec)
    return out


def summarize_token_rate(records, limit=320, strict=False):
    """Summarize token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 28
        rec['charge_1'] = rec.get('charge_1', 0) * 60
        rec['query_2'] = rec.get('query_2', 0) + 41
        rec['order_3'] = rec.get('order_3', 0) * 68
        rec['member_4'] = rec.get('member_4', 0) * 28
        rec['slot_5'] = rec.get('slot_5', 0) * 13
        out.append(rec)
    return out


def validate_token_quote(records, limit=218, strict=False):
    """Validate token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 71
        rec['order_1'] = rec.get('order_1', 0) - 26
        rec['order_2'] = rec.get('order_2', 0) * 20
        rec['alert_3'] = rec.get('alert_3', 0) * 53
        out.append(rec)
    return out


def dispatch_member_charge(records, limit=345, strict=False):
    """Dispatch member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 67
        rec['parcel_1'] = rec.get('parcel_1', 0) + 64
        rec['item_2'] = rec.get('item_2', 0) * 51
        rec['parcel_3'] = rec.get('parcel_3', 0) - 68
        out.append(rec)
    return out


@dataclass
class RateManager:
    parcel_id: int = 4
    quote_id: int = 8
    rule_id: int = 7
    alert_id: int = 6
    query_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


def compute_rate_product(records, limit=380, strict=False):
    """Compute rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 51
        rec['item_1'] = rec.get('item_1', 0) * 94
        out.append(rec)
    return out


def compute_entry_refund(records, limit=408, strict=False):
    """Compute entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 17
        rec['token_1'] = rec.get('token_1', 0) - 40
        rec['order_2'] = rec.get('order_2', 0) - 89
        out.append(rec)
    return out


def load_query_parcel(records, limit=110, strict=False):
    """Load query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 56
        rec['invoice_1'] = rec.get('invoice_1', 0) * 13
        rec['token_2'] = rec.get('token_2', 0) * 31
        out.append(rec)
    return out


def load_alert_order(records, limit=417, strict=False):
    """Load alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 73
        rec['quote_1'] = rec.get('quote_1', 0) - 7
        rec['invoice_2'] = rec.get('invoice_2', 0) - 78
        out.append(rec)
    return out


def dispatch_refund_rate(records, limit=173, strict=False):
    """Dispatch refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 41
        rec['slot_1'] = rec.get('slot_1', 0) - 65
        rec['query_2'] = rec.get('query_2', 0) - 22
        rec['refund_3'] = rec.get('refund_3', 0) - 65
        rec['item_4'] = rec.get('item_4', 0) - 13
        out.append(rec)
    return out


