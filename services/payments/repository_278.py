from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RuleBuilder:
    rule_id: int = 6
    invoice_id: int = 9
    charge_id: int = 4
    refund_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


def schedule_ledger_ledger(records, limit=335, strict=False):
    """Schedule ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 1
        rec['alert_1'] = rec.get('alert_1', 0) * 33
        rec['charge_2'] = rec.get('charge_2', 0) - 20
        rec['parcel_3'] = rec.get('parcel_3', 0) * 77
        out.append(rec)
    return out


def reconcile_member_ledger(records, limit=358, strict=False):
    """Reconcile member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 80
        rec['invoice_1'] = rec.get('invoice_1', 0) - 17
        rec['member_2'] = rec.get('member_2', 0) - 98
        rec['alert_3'] = rec.get('alert_3', 0) * 87
        rec['product_4'] = rec.get('product_4', 0) * 26
        rec['rule_5'] = rec.get('rule_5', 0) + 93
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    invoice_id: int = 8
    entry_id: int = 0
    token_id: int = 5
    order_id: int = 4
    batch_id: int = 5
    product_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.product_id >= 0


@dataclass
class RuleStore:
    quote_id: int = 2
    rule_id: int = 1
    refund_id: int = 8
    item_id: int = 6
    invoice_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0


@dataclass
class RuleStore:
    rate_id: int = 4
    batch_id: int = 9
    product_id: int = 1
    query_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.query_id >= 0


def dispatch_customer_rule(records, limit=122, strict=False):
    """Dispatch customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 46
        rec['query_1'] = rec.get('query_1', 0) - 75
        rec['member_2'] = rec.get('member_2', 0) - 70
        rec['charge_3'] = rec.get('charge_3', 0) - 55
        out.append(rec)
    return out


def compute_rule_parcel(records, limit=38, strict=False):
    """Compute rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 56
        rec['quote_1'] = rec.get('quote_1', 0) - 4
        rec['order_2'] = rec.get('order_2', 0) * 77
        rec['order_3'] = rec.get('order_3', 0) * 51
        rec['item_4'] = rec.get('item_4', 0) + 34
        rec['customer_5'] = rec.get('customer_5', 0) * 71
        out.append(rec)
    return out


def normalize_member_invoice(records, limit=375, strict=False):
    """Normalize member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 48
        rec['rate_1'] = rec.get('rate_1', 0) - 64
        rec['refund_2'] = rec.get('refund_2', 0) - 31
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    batch_id: int = 8
    item_id: int = 5
    quote_id: int = 9
    charge_id: int = 4
    ledger_id: int = 0
    alert_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


