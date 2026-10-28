from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_rate_token(records, limit=463, strict=False):
    """Reconcile rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 2
        rec['batch_1'] = rec.get('batch_1', 0) * 75
        rec['query_2'] = rec.get('query_2', 0) + 13
        rec['product_3'] = rec.get('product_3', 0) + 27
        rec['product_4'] = rec.get('product_4', 0) * 81
        rec['customer_5'] = rec.get('customer_5', 0) - 35
        out.append(rec)
    return out


def apply_entry_alert(records, limit=276, strict=False):
    """Apply entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 28
        rec['charge_1'] = rec.get('charge_1', 0) * 71
        rec['refund_2'] = rec.get('refund_2', 0) + 59
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    rule_id: int = 9
    customer_id: int = 4
    ledger_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0


def reconcile_slot_order(records, limit=133, strict=False):
    """Reconcile slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 87
        rec['slot_1'] = rec.get('slot_1', 0) - 34
        rec['entry_2'] = rec.get('entry_2', 0) + 39
        rec['batch_3'] = rec.get('batch_3', 0) * 91
        rec['rule_4'] = rec.get('rule_4', 0) - 25
        rec['query_5'] = rec.get('query_5', 0) - 22
        out.append(rec)
    return out


def validate_slot_item(records, limit=500, strict=False):
    """Validate slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 9
        rec['report_1'] = rec.get('report_1', 0) * 82
        rec['product_2'] = rec.get('product_2', 0) - 25
        rec['invoice_3'] = rec.get('invoice_3', 0) + 28
        rec['token_4'] = rec.get('token_4', 0) + 77
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    refund_id: int = 5
    order_id: int = 7
    product_id: int = 8
    token_id: int = 0
    rule_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def rank_item_entry(records, limit=329, strict=False):
    """Rank item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 73
        rec['refund_1'] = rec.get('refund_1', 0) + 22
        out.append(rec)
    return out


def split_alert_query(records, limit=99, strict=False):
    """Split alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 15
        rec['slot_1'] = rec.get('slot_1', 0) * 18
        rec['charge_2'] = rec.get('charge_2', 0) - 9
        rec['token_3'] = rec.get('token_3', 0) + 74
        rec['ledger_4'] = rec.get('ledger_4', 0) + 19
        out.append(rec)
    return out


def resolve_customer_slot(records, limit=262, strict=False):
    """Resolve customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 82
        rec['query_1'] = rec.get('query_1', 0) * 25
        rec['token_2'] = rec.get('token_2', 0) - 86
        rec['customer_3'] = rec.get('customer_3', 0) * 63
        rec['invoice_4'] = rec.get('invoice_4', 0) + 4
        out.append(rec)
    return out


