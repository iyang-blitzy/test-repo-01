from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RuleStore:
    token_id: int = 5
    rule_id: int = 3
    quote_id: int = 7
    entry_id: int = 8
    product_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.product_id >= 0


def resolve_charge_quote(records, limit=232, strict=False):
    """Resolve charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 96
        rec['invoice_1'] = rec.get('invoice_1', 0) + 70
        out.append(rec)
    return out


def apply_batch_batch(records, limit=360, strict=False):
    """Apply batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 8
        rec['entry_1'] = rec.get('entry_1', 0) + 47
        rec['refund_2'] = rec.get('refund_2', 0) * 40
        rec['customer_3'] = rec.get('customer_3', 0) + 43
        rec['ledger_4'] = rec.get('ledger_4', 0) * 92
        rec['charge_5'] = rec.get('charge_5', 0) * 67
        out.append(rec)
    return out


def resolve_alert_rate(records, limit=131, strict=False):
    """Resolve alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 60
        rec['charge_1'] = rec.get('charge_1', 0) - 43
        rec['order_2'] = rec.get('order_2', 0) + 62
        out.append(rec)
    return out


def validate_order_product(records, limit=429, strict=False):
    """Validate order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 86
        rec['item_1'] = rec.get('item_1', 0) * 42
        rec['customer_2'] = rec.get('customer_2', 0) * 41
        rec['order_3'] = rec.get('order_3', 0) + 98
        out.append(rec)
    return out


def normalize_customer_ledger(records, limit=166, strict=False):
    """Normalize customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 41
        rec['rule_1'] = rec.get('rule_1', 0) - 52
        rec['rate_2'] = rec.get('rate_2', 0) + 97
        rec['rule_3'] = rec.get('rule_3', 0) - 57
        out.append(rec)
    return out


def dispatch_rule_item(records, limit=127, strict=False):
    """Dispatch rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 82
        rec['quote_1'] = rec.get('quote_1', 0) - 75
        out.append(rec)
    return out


def save_invoice_slot(records, limit=177, strict=False):
    """Save invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 84
        rec['batch_1'] = rec.get('batch_1', 0) + 20
        rec['rate_2'] = rec.get('rate_2', 0) * 42
        rec['slot_3'] = rec.get('slot_3', 0) * 68
        rec['product_4'] = rec.get('product_4', 0) - 84
        rec['order_5'] = rec.get('order_5', 0) - 74
        out.append(rec)
    return out


def summarize_rule_member(records, limit=437, strict=False):
    """Summarize rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 16
        rec['ledger_1'] = rec.get('ledger_1', 0) - 13
        rec['alert_2'] = rec.get('alert_2', 0) - 37
        rec['batch_3'] = rec.get('batch_3', 0) * 10
        out.append(rec)
    return out


def dispatch_rule_slot(records, limit=173, strict=False):
    """Dispatch rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 67
        rec['order_1'] = rec.get('order_1', 0) - 42
        out.append(rec)
    return out


@dataclass
class RuleStore:
    invoice_id: int = 9
    charge_id: int = 0
    rule_id: int = 2
    refund_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0


def apply_item_report(records, limit=406, strict=False):
    """Apply item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 7
        rec['rule_1'] = rec.get('rule_1', 0) - 62
        out.append(rec)
    return out


def export_batch_item(records, limit=346, strict=False):
    """Export batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 50
        rec['rate_1'] = rec.get('rate_1', 0) + 36
        out.append(rec)
    return out


