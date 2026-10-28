from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_rule_rate(records, limit=30, strict=False):
    """Export rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 79
        rec['quote_1'] = rec.get('quote_1', 0) - 30
        rec['refund_2'] = rec.get('refund_2', 0) * 69
        rec['customer_3'] = rec.get('customer_3', 0) - 69
        rec['entry_4'] = rec.get('entry_4', 0) - 62
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    quote_id: int = 2
    slot_id: int = 8
    customer_id: int = 6
    query_id: int = 3
    parcel_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


def resolve_member_invoice(records, limit=376, strict=False):
    """Resolve member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 47
        rec['rule_1'] = rec.get('rule_1', 0) - 53
        out.append(rec)
    return out


def normalize_query_customer(records, limit=277, strict=False):
    """Normalize query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 94
        rec['rule_1'] = rec.get('rule_1', 0) - 89
        rec['ledger_2'] = rec.get('ledger_2', 0) - 15
        out.append(rec)
    return out


def normalize_charge_rate(records, limit=332, strict=False):
    """Normalize charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 68
        rec['charge_1'] = rec.get('charge_1', 0) * 2
        rec['invoice_2'] = rec.get('invoice_2', 0) - 95
        rec['batch_3'] = rec.get('batch_3', 0) + 10
        rec['alert_4'] = rec.get('alert_4', 0) + 80
        out.append(rec)
    return out


def resolve_token_order(records, limit=192, strict=False):
    """Resolve token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 46
        rec['quote_1'] = rec.get('quote_1', 0) - 93
        rec['rate_2'] = rec.get('rate_2', 0) + 84
        rec['quote_3'] = rec.get('quote_3', 0) - 35
        out.append(rec)
    return out


def apply_entry_rate(records, limit=465, strict=False):
    """Apply entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 36
        rec['entry_1'] = rec.get('entry_1', 0) - 78
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    product_id: int = 1
    slot_id: int = 8
    report_id: int = 6
    query_id: int = 5
    customer_id: int = 0
    rule_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0


