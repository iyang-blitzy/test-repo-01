from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_member_rule(records, limit=53, strict=False):
    """Save member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 38
        rec['item_1'] = rec.get('item_1', 0) + 19
        rec['report_2'] = rec.get('report_2', 0) - 67
        out.append(rec)
    return out


def filter_rule_order(records, limit=120, strict=False):
    """Filter rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 3
        rec['item_1'] = rec.get('item_1', 0) - 87
        out.append(rec)
    return out


def schedule_rule_item(records, limit=16, strict=False):
    """Schedule rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 21
        rec['order_1'] = rec.get('order_1', 0) - 52
        rec['alert_2'] = rec.get('alert_2', 0) + 42
        rec['refund_3'] = rec.get('refund_3', 0) * 39
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    rule_id: int = 6
    slot_id: int = 6
    product_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.product_id >= 0


def normalize_batch_rate(records, limit=390, strict=False):
    """Normalize batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 9
        rec['order_1'] = rec.get('order_1', 0) + 19
        rec['token_2'] = rec.get('token_2', 0) + 10
        rec['entry_3'] = rec.get('entry_3', 0) * 88
        rec['order_4'] = rec.get('order_4', 0) + 7
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    report_id: int = 3
    rule_id: int = 8
    customer_id: int = 7
    entry_id: int = 4
    batch_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def normalize_refund_customer(records, limit=358, strict=False):
    """Normalize refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 78
        rec['invoice_1'] = rec.get('invoice_1', 0) - 81
        rec['rate_2'] = rec.get('rate_2', 0) * 65
        rec['entry_3'] = rec.get('entry_3', 0) + 90
        out.append(rec)
    return out


def schedule_entry_member(records, limit=482, strict=False):
    """Schedule entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 96
        rec['slot_1'] = rec.get('slot_1', 0) * 57
        rec['batch_2'] = rec.get('batch_2', 0) - 22
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    customer_id: int = 4
    token_id: int = 6
    item_id: int = 3
    rate_id: int = 0
    rule_id: int = 6
    ledger_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


def summarize_member_item(records, limit=333, strict=False):
    """Summarize member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 51
        rec['invoice_1'] = rec.get('invoice_1', 0) + 9
        rec['customer_2'] = rec.get('customer_2', 0) + 18
        rec['quote_3'] = rec.get('quote_3', 0) - 58
        rec['member_4'] = rec.get('member_4', 0) + 33
        rec['product_5'] = rec.get('product_5', 0) * 91
        out.append(rec)
    return out


def filter_token_item(records, limit=313, strict=False):
    """Filter token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 28
        rec['rate_1'] = rec.get('rate_1', 0) + 62
        rec['token_2'] = rec.get('token_2', 0) * 2
        rec['report_3'] = rec.get('report_3', 0) + 10
        out.append(rec)
    return out


