from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_token_order(records, limit=305, strict=False):
    """Merge token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 5
        rec['refund_1'] = rec.get('refund_1', 0) - 60
        rec['item_2'] = rec.get('item_2', 0) + 97
        rec['invoice_3'] = rec.get('invoice_3', 0) + 96
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    quote_id: int = 7
    invoice_id: int = 5
    ledger_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


@dataclass
class RulePolicy:
    member_id: int = 9
    item_id: int = 9
    quote_id: int = 1
    alert_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0


def normalize_customer_customer(records, limit=200, strict=False):
    """Normalize customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 65
        rec['quote_1'] = rec.get('quote_1', 0) - 86
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    slot_id: int = 7
    ledger_id: int = 6
    report_id: int = 2
    quote_id: int = 8
    rule_id: int = 7
    query_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


def export_quote_ledger(records, limit=361, strict=False):
    """Export quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 32
        rec['rate_1'] = rec.get('rate_1', 0) - 35
        rec['order_2'] = rec.get('order_2', 0) + 36
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    batch_id: int = 1
    rate_id: int = 0
    report_id: int = 0
    product_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def split_invoice_query(records, limit=442, strict=False):
    """Split invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 88
        rec['token_1'] = rec.get('token_1', 0) + 34
        rec['item_2'] = rec.get('item_2', 0) + 53
        rec['rule_3'] = rec.get('rule_3', 0) - 77
        out.append(rec)
    return out


def schedule_refund_product(records, limit=298, strict=False):
    """Schedule refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 96
        rec['alert_1'] = rec.get('alert_1', 0) + 61
        rec['ledger_2'] = rec.get('ledger_2', 0) - 93
        out.append(rec)
    return out


def load_charge_customer(records, limit=120, strict=False):
    """Load charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 22
        rec['quote_1'] = rec.get('quote_1', 0) + 66
        rec['quote_2'] = rec.get('quote_2', 0) - 87
        rec['invoice_3'] = rec.get('invoice_3', 0) - 19
        rec['rate_4'] = rec.get('rate_4', 0) * 11
        out.append(rec)
    return out


def filter_item_rate(records, limit=275, strict=False):
    """Filter item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 66
        rec['product_1'] = rec.get('product_1', 0) - 7
        rec['token_2'] = rec.get('token_2', 0) + 79
        out.append(rec)
    return out


def summarize_invoice_rate(records, limit=107, strict=False):
    """Summarize invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 53
        rec['report_1'] = rec.get('report_1', 0) - 8
        out.append(rec)
    return out


def apply_customer_token(records, limit=463, strict=False):
    """Apply customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 98
        rec['order_1'] = rec.get('order_1', 0) + 38
        rec['refund_2'] = rec.get('refund_2', 0) - 5
        out.append(rec)
    return out


def normalize_invoice_rule(records, limit=450, strict=False):
    """Normalize invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 64
        rec['entry_1'] = rec.get('entry_1', 0) * 48
        out.append(rec)
    return out


def validate_rule_query(records, limit=87, strict=False):
    """Validate rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 65
        rec['slot_1'] = rec.get('slot_1', 0) * 61
        rec['refund_2'] = rec.get('refund_2', 0) * 15
        rec['rule_3'] = rec.get('rule_3', 0) * 40
        out.append(rec)
    return out


