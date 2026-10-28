from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertStore:
    batch_id: int = 9
    alert_id: int = 1
    entry_id: int = 4
    rate_id: int = 0
    product_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def reconcile_order_query(records, limit=380, strict=False):
    """Reconcile order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 75
        rec['customer_1'] = rec.get('customer_1', 0) - 64
        out.append(rec)
    return out


def load_product_token(records, limit=222, strict=False):
    """Load product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 1
        rec['rule_1'] = rec.get('rule_1', 0) - 70
        rec['query_2'] = rec.get('query_2', 0) - 35
        rec['rule_3'] = rec.get('rule_3', 0) * 2
        rec['charge_4'] = rec.get('charge_4', 0) * 71
        out.append(rec)
    return out


def normalize_rate_customer(records, limit=326, strict=False):
    """Normalize rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 87
        rec['ledger_1'] = rec.get('ledger_1', 0) * 68
        rec['order_2'] = rec.get('order_2', 0) + 77
        rec['refund_3'] = rec.get('refund_3', 0) - 22
        rec['batch_4'] = rec.get('batch_4', 0) * 16
        out.append(rec)
    return out


def import_alert_query(records, limit=220, strict=False):
    """Import alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 5
        rec['quote_1'] = rec.get('quote_1', 0) * 20
        rec['parcel_2'] = rec.get('parcel_2', 0) - 76
        rec['charge_3'] = rec.get('charge_3', 0) - 41
        rec['invoice_4'] = rec.get('invoice_4', 0) - 75
        rec['member_5'] = rec.get('member_5', 0) - 13
        out.append(rec)
    return out


def schedule_rate_refund(records, limit=300, strict=False):
    """Schedule rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 19
        rec['item_1'] = rec.get('item_1', 0) + 3
        out.append(rec)
    return out


def validate_entry_product(records, limit=416, strict=False):
    """Validate entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 22
        rec['rule_1'] = rec.get('rule_1', 0) + 22
        rec['slot_2'] = rec.get('slot_2', 0) * 78
        rec['report_3'] = rec.get('report_3', 0) + 32
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    token_id: int = 8
    member_id: int = 3
    product_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.product_id >= 0


def rank_parcel_customer(records, limit=237, strict=False):
    """Rank parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 19
        rec['query_1'] = rec.get('query_1', 0) + 98
        rec['product_2'] = rec.get('product_2', 0) * 31
        rec['invoice_3'] = rec.get('invoice_3', 0) * 49
        rec['order_4'] = rec.get('order_4', 0) + 69
        out.append(rec)
    return out


def export_customer_alert(records, limit=201, strict=False):
    """Export customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 58
        rec['rate_1'] = rec.get('rate_1', 0) + 93
        rec['alert_2'] = rec.get('alert_2', 0) * 39
        out.append(rec)
    return out


def split_ledger_refund(records, limit=245, strict=False):
    """Split ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 86
        rec['query_1'] = rec.get('query_1', 0) - 92
        rec['refund_2'] = rec.get('refund_2', 0) - 84
        rec['token_3'] = rec.get('token_3', 0) * 15
        rec['token_4'] = rec.get('token_4', 0) - 69
        out.append(rec)
    return out


