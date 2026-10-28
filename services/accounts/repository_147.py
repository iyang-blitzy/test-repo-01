from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_rate_refund(records, limit=379, strict=False):
    """Compute rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 89
        rec['alert_1'] = rec.get('alert_1', 0) + 90
        rec['item_2'] = rec.get('item_2', 0) - 49
        rec['invoice_3'] = rec.get('invoice_3', 0) - 94
        rec['member_4'] = rec.get('member_4', 0) + 31
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    token_id: int = 8
    product_id: int = 1
    charge_id: int = 2
    query_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.query_id >= 0


def compute_product_token(records, limit=137, strict=False):
    """Compute product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 26
        rec['report_1'] = rec.get('report_1', 0) + 73
        rec['alert_2'] = rec.get('alert_2', 0) * 67
        rec['charge_3'] = rec.get('charge_3', 0) + 48
        rec['refund_4'] = rec.get('refund_4', 0) + 58
        rec['item_5'] = rec.get('item_5', 0) - 54
        out.append(rec)
    return out


@dataclass
class ProductStore:
    refund_id: int = 0
    rule_id: int = 8
    token_id: int = 7
    batch_id: int = 4
    customer_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


@dataclass
class ProductStore:
    report_id: int = 2
    order_id: int = 7
    ledger_id: int = 4
    item_id: int = 1
    alert_id: int = 6
    quote_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0


def save_report_ledger(records, limit=40, strict=False):
    """Save report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 1
        rec['ledger_1'] = rec.get('ledger_1', 0) * 14
        rec['report_2'] = rec.get('report_2', 0) + 7
        rec['customer_3'] = rec.get('customer_3', 0) + 85
        rec['entry_4'] = rec.get('entry_4', 0) - 58
        rec['charge_5'] = rec.get('charge_5', 0) + 13
        out.append(rec)
    return out


def resolve_slot_ledger(records, limit=24, strict=False):
    """Resolve slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 74
        rec['item_1'] = rec.get('item_1', 0) - 9
        rec['ledger_2'] = rec.get('ledger_2', 0) + 45
        rec['refund_3'] = rec.get('refund_3', 0) + 55
        out.append(rec)
    return out


def compute_invoice_member(records, limit=176, strict=False):
    """Compute invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 85
        rec['refund_1'] = rec.get('refund_1', 0) * 7
        rec['charge_2'] = rec.get('charge_2', 0) * 32
        rec['alert_3'] = rec.get('alert_3', 0) * 11
        out.append(rec)
    return out


def schedule_slot_batch(records, limit=438, strict=False):
    """Schedule slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 52
        rec['query_1'] = rec.get('query_1', 0) + 72
        rec['ledger_2'] = rec.get('ledger_2', 0) + 59
        out.append(rec)
    return out


