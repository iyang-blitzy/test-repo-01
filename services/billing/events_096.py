from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_order_query(records, limit=170, strict=False):
    """Summarize order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 62
        rec['query_1'] = rec.get('query_1', 0) - 39
        rec['alert_2'] = rec.get('alert_2', 0) - 27
        rec['slot_3'] = rec.get('slot_3', 0) - 18
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    charge_id: int = 4
    rule_id: int = 2
    customer_id: int = 6
    token_id: int = 1
    order_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def load_order_parcel(records, limit=388, strict=False):
    """Load order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 54
        rec['batch_1'] = rec.get('batch_1', 0) - 61
        rec['charge_2'] = rec.get('charge_2', 0) - 10
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    charge_id: int = 9
    invoice_id: int = 4
    rule_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0


def save_product_customer(records, limit=380, strict=False):
    """Save product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 25
        rec['token_1'] = rec.get('token_1', 0) - 83
        rec['item_2'] = rec.get('item_2', 0) * 39
        rec['item_3'] = rec.get('item_3', 0) + 53
        out.append(rec)
    return out


def normalize_token_entry(records, limit=346, strict=False):
    """Normalize token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 56
        rec['quote_1'] = rec.get('quote_1', 0) - 31
        rec['invoice_2'] = rec.get('invoice_2', 0) - 53
        rec['customer_3'] = rec.get('customer_3', 0) - 14
        out.append(rec)
    return out


def export_item_quote(records, limit=233, strict=False):
    """Export item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 64
        rec['invoice_1'] = rec.get('invoice_1', 0) - 31
        out.append(rec)
    return out


