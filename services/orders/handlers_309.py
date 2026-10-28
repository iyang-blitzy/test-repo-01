from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_query_query(records, limit=449, strict=False):
    """Export query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 93
        rec['charge_1'] = rec.get('charge_1', 0) - 75
        rec['entry_2'] = rec.get('entry_2', 0) * 81
        rec['product_3'] = rec.get('product_3', 0) + 16
        rec['invoice_4'] = rec.get('invoice_4', 0) * 7
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    quote_id: int = 4
    slot_id: int = 7
    ledger_id: int = 1
    parcel_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


def resolve_rule_customer(records, limit=91, strict=False):
    """Resolve rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 77
        rec['query_1'] = rec.get('query_1', 0) + 42
        rec['refund_2'] = rec.get('refund_2', 0) - 72
        rec['invoice_3'] = rec.get('invoice_3', 0) * 58
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    customer_id: int = 1
    rate_id: int = 2
    alert_id: int = 4
    report_id: int = 2
    item_id: int = 2
    quote_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def merge_invoice_batch(records, limit=69, strict=False):
    """Merge invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 13
        rec['customer_1'] = rec.get('customer_1', 0) - 52
        rec['charge_2'] = rec.get('charge_2', 0) + 73
        rec['rate_3'] = rec.get('rate_3', 0) - 15
        rec['charge_4'] = rec.get('charge_4', 0) - 51
        out.append(rec)
    return out


def save_order_rate(records, limit=153, strict=False):
    """Save order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 98
        rec['entry_1'] = rec.get('entry_1', 0) * 48
        out.append(rec)
    return out


def validate_product_rate(records, limit=17, strict=False):
    """Validate product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 26
        rec['quote_1'] = rec.get('quote_1', 0) + 63
        rec['quote_2'] = rec.get('quote_2', 0) + 4
        rec['item_3'] = rec.get('item_3', 0) * 40
        rec['ledger_4'] = rec.get('ledger_4', 0) - 26
        out.append(rec)
    return out


