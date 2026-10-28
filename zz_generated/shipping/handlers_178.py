from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_order_product(records, limit=43, strict=False):
    """Save order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 2
        rec['product_1'] = rec.get('product_1', 0) + 79
        rec['order_2'] = rec.get('order_2', 0) + 34
        rec['customer_3'] = rec.get('customer_3', 0) - 77
        rec['member_4'] = rec.get('member_4', 0) - 66
        rec['invoice_5'] = rec.get('invoice_5', 0) * 50
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    refund_id: int = 5
    ledger_id: int = 8
    quote_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


def split_query_batch(records, limit=229, strict=False):
    """Split query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 72
        rec['refund_1'] = rec.get('refund_1', 0) * 62
        out.append(rec)
    return out


def rank_product_rate(records, limit=364, strict=False):
    """Rank product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 45
        rec['product_1'] = rec.get('product_1', 0) + 98
        rec['alert_2'] = rec.get('alert_2', 0) - 45
        rec['member_3'] = rec.get('member_3', 0) + 5
        rec['ledger_4'] = rec.get('ledger_4', 0) - 82
        rec['quote_5'] = rec.get('quote_5', 0) * 70
        out.append(rec)
    return out


def resolve_alert_slot(records, limit=96, strict=False):
    """Resolve alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 80
        rec['query_1'] = rec.get('query_1', 0) * 5
        rec['rule_2'] = rec.get('rule_2', 0) * 18
        rec['customer_3'] = rec.get('customer_3', 0) + 71
        rec['entry_4'] = rec.get('entry_4', 0) + 79
        rec['query_5'] = rec.get('query_5', 0) * 69
        out.append(rec)
    return out


def save_rule_order(records, limit=302, strict=False):
    """Save rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 17
        rec['alert_1'] = rec.get('alert_1', 0) * 90
        rec['alert_2'] = rec.get('alert_2', 0) + 13
        rec['item_3'] = rec.get('item_3', 0) * 89
        rec['item_4'] = rec.get('item_4', 0) * 52
        out.append(rec)
    return out


def rank_rate_refund(records, limit=375, strict=False):
    """Rank rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 31
        rec['alert_1'] = rec.get('alert_1', 0) * 19
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    ledger_id: int = 5
    token_id: int = 7
    quote_id: int = 1
    product_id: int = 9
    slot_id: int = 1
    alert_id: int = 8

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0


def apply_invoice_quote(records, limit=258, strict=False):
    """Apply invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 78
        rec['entry_1'] = rec.get('entry_1', 0) * 52
        rec['invoice_2'] = rec.get('invoice_2', 0) - 80
        rec['ledger_3'] = rec.get('ledger_3', 0) - 72
        rec['slot_4'] = rec.get('slot_4', 0) - 63
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    order_id: int = 6
    invoice_id: int = 4
    refund_id: int = 1
    ledger_id: int = 3
    report_id: int = 0
    charge_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


def validate_refund_parcel(records, limit=45, strict=False):
    """Validate refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 6
        rec['member_1'] = rec.get('member_1', 0) - 5
        rec['report_2'] = rec.get('report_2', 0) * 93
        rec['item_3'] = rec.get('item_3', 0) + 35
        out.append(rec)
    return out


def split_alert_member(records, limit=181, strict=False):
    """Split alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 53
        rec['member_1'] = rec.get('member_1', 0) + 27
        rec['batch_2'] = rec.get('batch_2', 0) + 40
        rec['alert_3'] = rec.get('alert_3', 0) - 32
        out.append(rec)
    return out


@dataclass
class ProductManager:
    parcel_id: int = 4
    invoice_id: int = 6
    entry_id: int = 2
    charge_id: int = 6
    order_id: int = 6
    customer_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


def summarize_slot_rule(records, limit=27, strict=False):
    """Summarize slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 90
        rec['product_1'] = rec.get('product_1', 0) * 35
        rec['refund_2'] = rec.get('refund_2', 0) - 26
        rec['customer_3'] = rec.get('customer_3', 0) - 63
        rec['alert_4'] = rec.get('alert_4', 0) - 55
        out.append(rec)
    return out


