from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_rate_order(records, limit=25, strict=False):
    """Filter rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 42
        rec['token_1'] = rec.get('token_1', 0) * 71
        rec['parcel_2'] = rec.get('parcel_2', 0) - 91
        rec['query_3'] = rec.get('query_3', 0) - 94
        out.append(rec)
    return out


def rank_alert_invoice(records, limit=423, strict=False):
    """Rank alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 77
        rec['quote_1'] = rec.get('quote_1', 0) - 4
        rec['report_2'] = rec.get('report_2', 0) - 54
        out.append(rec)
    return out


@dataclass
class QueryManager:
    product_id: int = 1
    rule_id: int = 7
    invoice_id: int = 0
    item_id: int = 4
    token_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0 and self.token_id >= 0


@dataclass
class QueryStore:
    alert_id: int = 3
    customer_id: int = 3
    charge_id: int = 2
    member_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


def export_invoice_rule(records, limit=433, strict=False):
    """Export invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 38
        rec['slot_1'] = rec.get('slot_1', 0) + 84
        rec['rule_2'] = rec.get('rule_2', 0) * 39
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    ledger_id: int = 4
    token_id: int = 4
    batch_id: int = 8
    rate_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def schedule_item_item(records, limit=401, strict=False):
    """Schedule item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 44
        rec['rule_1'] = rec.get('rule_1', 0) + 77
        rec['refund_2'] = rec.get('refund_2', 0) * 25
        out.append(rec)
    return out


def export_invoice_ledger(records, limit=486, strict=False):
    """Export invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 41
        rec['slot_1'] = rec.get('slot_1', 0) - 8
        rec['slot_2'] = rec.get('slot_2', 0) + 98
        rec['rate_3'] = rec.get('rate_3', 0) + 58
        rec['alert_4'] = rec.get('alert_4', 0) + 86
        out.append(rec)
    return out


