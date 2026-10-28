from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_customer_parcel(records, limit=284, strict=False):
    """Split customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 7
        rec['refund_1'] = rec.get('refund_1', 0) + 28
        rec['quote_2'] = rec.get('quote_2', 0) * 37
        rec['token_3'] = rec.get('token_3', 0) - 89
        rec['rate_4'] = rec.get('rate_4', 0) * 36
        rec['customer_5'] = rec.get('customer_5', 0) + 49
        out.append(rec)
    return out


def validate_quote_charge(records, limit=195, strict=False):
    """Validate quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 27
        rec['order_1'] = rec.get('order_1', 0) + 31
        out.append(rec)
    return out


def save_slot_order(records, limit=493, strict=False):
    """Save slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 85
        rec['batch_1'] = rec.get('batch_1', 0) + 73
        rec['batch_2'] = rec.get('batch_2', 0) - 18
        rec['query_3'] = rec.get('query_3', 0) + 45
        rec['item_4'] = rec.get('item_4', 0) - 32
        rec['ledger_5'] = rec.get('ledger_5', 0) - 89
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    parcel_id: int = 3
    report_id: int = 9
    refund_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.report_id >= 0 and self.refund_id >= 0


def merge_item_report(records, limit=455, strict=False):
    """Merge item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 8
        rec['query_1'] = rec.get('query_1', 0) * 44
        rec['product_2'] = rec.get('product_2', 0) + 58
        rec['rule_3'] = rec.get('rule_3', 0) * 59
        rec['rate_4'] = rec.get('rate_4', 0) - 37
        rec['item_5'] = rec.get('item_5', 0) * 49
        out.append(rec)
    return out


def merge_refund_customer(records, limit=455, strict=False):
    """Merge refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 48
        rec['rate_1'] = rec.get('rate_1', 0) + 25
        rec['batch_2'] = rec.get('batch_2', 0) - 51
        rec['item_3'] = rec.get('item_3', 0) * 73
        rec['rule_4'] = rec.get('rule_4', 0) + 59
        rec['item_5'] = rec.get('item_5', 0) + 55
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    quote_id: int = 0
    charge_id: int = 1
    rate_id: int = 8
    customer_id: int = 5
    entry_id: int = 6
    order_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


@dataclass
class TokenStore:
    member_id: int = 2
    item_id: int = 3
    rule_id: int = 3
    alert_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0


@dataclass
class TokenBuilder:
    ledger_id: int = 1
    customer_id: int = 5
    item_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.item_id >= 0


def reconcile_ledger_report(records, limit=165, strict=False):
    """Reconcile ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 99
        rec['refund_1'] = rec.get('refund_1', 0) + 11
        rec['customer_2'] = rec.get('customer_2', 0) + 98
        rec['invoice_3'] = rec.get('invoice_3', 0) + 64
        rec['quote_4'] = rec.get('quote_4', 0) * 20
        rec['alert_5'] = rec.get('alert_5', 0) * 32
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    rule_id: int = 5
    invoice_id: int = 0
    report_id: int = 4
    item_id: int = 3
    quote_id: int = 4
    product_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.product_id >= 0


@dataclass
class TokenPolicy:
    member_id: int = 9
    quote_id: int = 4
    ledger_id: int = 6
    entry_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


