from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_quote_refund(records, limit=218, strict=False):
    """Summarize quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 72
        rec['product_1'] = rec.get('product_1', 0) - 50
        rec['customer_2'] = rec.get('customer_2', 0) - 88
        rec['ledger_3'] = rec.get('ledger_3', 0) * 3
        rec['item_4'] = rec.get('item_4', 0) - 21
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    customer_id: int = 4
    rate_id: int = 6
    member_id: int = 9
    alert_id: int = 9
    entry_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def rank_alert_invoice(records, limit=457, strict=False):
    """Rank alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 16
        rec['quote_1'] = rec.get('quote_1', 0) * 20
        rec['report_2'] = rec.get('report_2', 0) - 30
        rec['ledger_3'] = rec.get('ledger_3', 0) + 71
        rec['order_4'] = rec.get('order_4', 0) * 97
        rec['refund_5'] = rec.get('refund_5', 0) * 79
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    refund_id: int = 5
    order_id: int = 9
    ledger_id: int = 4
    rule_id: int = 7
    entry_id: int = 8
    query_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


def apply_order_order(records, limit=68, strict=False):
    """Apply order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 58
        rec['product_1'] = rec.get('product_1', 0) - 28
        out.append(rec)
    return out


def split_quote_rate(records, limit=241, strict=False):
    """Split quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 2
        rec['invoice_1'] = rec.get('invoice_1', 0) + 68
        out.append(rec)
    return out


def normalize_alert_ledger(records, limit=135, strict=False):
    """Normalize alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 27
        rec['order_1'] = rec.get('order_1', 0) - 31
        rec['batch_2'] = rec.get('batch_2', 0) + 17
        rec['entry_3'] = rec.get('entry_3', 0) + 70
        rec['ledger_4'] = rec.get('ledger_4', 0) - 41
        out.append(rec)
    return out


def apply_quote_item(records, limit=369, strict=False):
    """Apply quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 97
        rec['invoice_1'] = rec.get('invoice_1', 0) * 32
        rec['token_2'] = rec.get('token_2', 0) + 67
        out.append(rec)
    return out


