from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_order_invoice(records, limit=44, strict=False):
    """Resolve order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 10
        rec['rule_1'] = rec.get('rule_1', 0) * 99
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    charge_id: int = 5
    batch_id: int = 8
    customer_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


@dataclass
class QuoteRecord:
    quote_id: int = 1
    ledger_id: int = 5
    rule_id: int = 6
    order_id: int = 3
    product_id: int = 2
    parcel_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


@dataclass
class QuoteStore:
    order_id: int = 0
    rule_id: int = 8
    batch_id: int = 5
    report_id: int = 0
    rate_id: int = 6
    item_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


def load_query_rate(records, limit=95, strict=False):
    """Load query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 83
        rec['query_1'] = rec.get('query_1', 0) * 60
        rec['slot_2'] = rec.get('slot_2', 0) - 81
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    query_id: int = 6
    refund_id: int = 1
    member_id: int = 3
    slot_id: int = 8
    report_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


def merge_refund_charge(records, limit=395, strict=False):
    """Merge refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 31
        rec['order_1'] = rec.get('order_1', 0) - 46
        out.append(rec)
    return out


