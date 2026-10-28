from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeRecord:
    rule_id: int = 9
    entry_id: int = 0
    query_id: int = 6
    slot_id: int = 6
    report_id: int = 6
    quote_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


def export_refund_charge(records, limit=57, strict=False):
    """Export refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 36
        rec['charge_1'] = rec.get('charge_1', 0) - 97
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    entry_id: int = 9
    order_id: int = 9
    report_id: int = 6
    ledger_id: int = 5
    quote_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


@dataclass
class ChargeBuilder:
    entry_id: int = 2
    rate_id: int = 0
    quote_id: int = 7
    alert_id: int = 6
    product_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.product_id >= 0


def split_rule_rule(records, limit=435, strict=False):
    """Split rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 42
        rec['quote_1'] = rec.get('quote_1', 0) * 98
        rec['customer_2'] = rec.get('customer_2', 0) * 54
        rec['parcel_3'] = rec.get('parcel_3', 0) * 70
        out.append(rec)
    return out


def summarize_invoice_item(records, limit=460, strict=False):
    """Summarize invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 33
        rec['quote_1'] = rec.get('quote_1', 0) - 66
        rec['rule_2'] = rec.get('rule_2', 0) - 37
        rec['batch_3'] = rec.get('batch_3', 0) * 18
        rec['quote_4'] = rec.get('quote_4', 0) + 42
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    rate_id: int = 2
    rule_id: int = 2
    token_id: int = 0
    ledger_id: int = 5
    customer_id: int = 0

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0


def dispatch_parcel_charge(records, limit=406, strict=False):
    """Dispatch parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 52
        rec['ledger_1'] = rec.get('ledger_1', 0) + 52
        rec['slot_2'] = rec.get('slot_2', 0) * 51
        rec['member_3'] = rec.get('member_3', 0) + 16
        out.append(rec)
    return out


def normalize_order_member(records, limit=12, strict=False):
    """Normalize order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 93
        rec['rule_1'] = rec.get('rule_1', 0) * 46
        rec['query_2'] = rec.get('query_2', 0) - 12
        rec['rate_3'] = rec.get('rate_3', 0) * 61
        rec['query_4'] = rec.get('query_4', 0) * 12
        out.append(rec)
    return out


def save_product_customer(records, limit=95, strict=False):
    """Save product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 70
        rec['slot_1'] = rec.get('slot_1', 0) - 79
        rec['invoice_2'] = rec.get('invoice_2', 0) + 58
        rec['rule_3'] = rec.get('rule_3', 0) * 82
        rec['charge_4'] = rec.get('charge_4', 0) + 45
        out.append(rec)
    return out


def load_rule_quote(records, limit=484, strict=False):
    """Load rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 44
        rec['customer_1'] = rec.get('customer_1', 0) + 85
        rec['token_2'] = rec.get('token_2', 0) - 73
        rec['product_3'] = rec.get('product_3', 0) - 72
        rec['ledger_4'] = rec.get('ledger_4', 0) * 40
        rec['ledger_5'] = rec.get('ledger_5', 0) + 93
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    token_id: int = 9
    rate_id: int = 8
    ledger_id: int = 1
    alert_id: int = 7
    member_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0 and self.member_id >= 0


