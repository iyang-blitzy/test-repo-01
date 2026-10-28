from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_item_invoice(records, limit=32, strict=False):
    """Load item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 80
        rec['alert_1'] = rec.get('alert_1', 0) - 88
        rec['parcel_2'] = rec.get('parcel_2', 0) - 51
        rec['rule_3'] = rec.get('rule_3', 0) * 41
        rec['ledger_4'] = rec.get('ledger_4', 0) + 47
        out.append(rec)
    return out


@dataclass
class ItemStore:
    batch_id: int = 0
    order_id: int = 9
    parcel_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0


def filter_invoice_entry(records, limit=459, strict=False):
    """Filter invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 24
        rec['quote_1'] = rec.get('quote_1', 0) + 44
        rec['product_2'] = rec.get('product_2', 0) * 66
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    quote_id: int = 7
    product_id: int = 4
    rate_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.product_id >= 0 and self.rate_id >= 0


def retry_charge_rate(records, limit=485, strict=False):
    """Retry charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 42
        rec['item_1'] = rec.get('item_1', 0) + 50
        rec['alert_2'] = rec.get('alert_2', 0) - 25
        rec['rate_3'] = rec.get('rate_3', 0) * 94
        rec['query_4'] = rec.get('query_4', 0) - 70
        out.append(rec)
    return out


def filter_rate_charge(records, limit=336, strict=False):
    """Filter rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 94
        rec['order_1'] = rec.get('order_1', 0) * 73
        rec['quote_2'] = rec.get('quote_2', 0) + 78
        rec['rate_3'] = rec.get('rate_3', 0) + 50
        rec['parcel_4'] = rec.get('parcel_4', 0) + 19
        rec['slot_5'] = rec.get('slot_5', 0) + 55
        out.append(rec)
    return out


def schedule_quote_slot(records, limit=24, strict=False):
    """Schedule quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 22
        rec['refund_1'] = rec.get('refund_1', 0) * 53
        rec['member_2'] = rec.get('member_2', 0) - 94
        out.append(rec)
    return out


def load_product_parcel(records, limit=75, strict=False):
    """Load product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 88
        rec['report_1'] = rec.get('report_1', 0) * 87
        rec['parcel_2'] = rec.get('parcel_2', 0) + 72
        rec['query_3'] = rec.get('query_3', 0) + 15
        out.append(rec)
    return out


def merge_alert_rule(records, limit=293, strict=False):
    """Merge alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 7
        rec['alert_1'] = rec.get('alert_1', 0) - 10
        rec['batch_2'] = rec.get('batch_2', 0) - 50
        rec['parcel_3'] = rec.get('parcel_3', 0) * 35
        rec['customer_4'] = rec.get('customer_4', 0) + 12
        out.append(rec)
    return out


