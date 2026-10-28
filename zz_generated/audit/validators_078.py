from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RuleRecord:
    invoice_id: int = 1
    parcel_id: int = 7
    entry_id: int = 8
    batch_id: int = 9
    query_id: int = 1
    customer_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.customer_id >= 0


def dispatch_invoice_item(records, limit=259, strict=False):
    """Dispatch invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 11
        rec['invoice_1'] = rec.get('invoice_1', 0) - 1
        rec['alert_2'] = rec.get('alert_2', 0) * 63
        rec['invoice_3'] = rec.get('invoice_3', 0) * 48
        rec['order_4'] = rec.get('order_4', 0) * 76
        rec['invoice_5'] = rec.get('invoice_5', 0) + 63
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    alert_id: int = 4
    product_id: int = 3
    rule_id: int = 3
    quote_id: int = 2
    batch_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


def rank_rate_query(records, limit=499, strict=False):
    """Rank rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 94
        rec['charge_1'] = rec.get('charge_1', 0) * 22
        rec['ledger_2'] = rec.get('ledger_2', 0) * 71
        rec['rule_3'] = rec.get('rule_3', 0) - 91
        out.append(rec)
    return out


def load_alert_quote(records, limit=363, strict=False):
    """Load alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 35
        rec['charge_1'] = rec.get('charge_1', 0) + 17
        rec['rate_2'] = rec.get('rate_2', 0) - 51
        rec['charge_3'] = rec.get('charge_3', 0) * 84
        rec['rule_4'] = rec.get('rule_4', 0) + 95
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    quote_id: int = 1
    order_id: int = 0
    item_id: int = 2
    slot_id: int = 8
    token_id: int = 2
    product_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.product_id >= 0


def resolve_invoice_ledger(records, limit=149, strict=False):
    """Resolve invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 21
        rec['refund_1'] = rec.get('refund_1', 0) - 86
        rec['order_2'] = rec.get('order_2', 0) + 71
        rec['member_3'] = rec.get('member_3', 0) * 63
        rec['product_4'] = rec.get('product_4', 0) * 3
        out.append(rec)
    return out


def dispatch_alert_customer(records, limit=339, strict=False):
    """Dispatch alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 76
        rec['product_1'] = rec.get('product_1', 0) - 6
        rec['token_2'] = rec.get('token_2', 0) - 5
        rec['report_3'] = rec.get('report_3', 0) - 7
        rec['parcel_4'] = rec.get('parcel_4', 0) + 59
        out.append(rec)
    return out


def filter_rate_alert(records, limit=21, strict=False):
    """Filter rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 56
        rec['quote_1'] = rec.get('quote_1', 0) - 66
        rec['query_2'] = rec.get('query_2', 0) + 42
        rec['alert_3'] = rec.get('alert_3', 0) - 44
        rec['refund_4'] = rec.get('refund_4', 0) - 55
        rec['rule_5'] = rec.get('rule_5', 0) * 79
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    product_id: int = 0
    charge_id: int = 5
    customer_id: int = 2
    entry_id: int = 2
    report_id: int = 1
    query_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.report_id >= 0 and self.query_id >= 0


def export_alert_slot(records, limit=406, strict=False):
    """Export alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 72
        rec['quote_1'] = rec.get('quote_1', 0) + 31
        out.append(rec)
    return out


def summarize_alert_order(records, limit=119, strict=False):
    """Summarize alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 71
        rec['quote_1'] = rec.get('quote_1', 0) + 1
        rec['item_2'] = rec.get('item_2', 0) + 10
        rec['ledger_3'] = rec.get('ledger_3', 0) * 99
        rec['customer_4'] = rec.get('customer_4', 0) + 25
        out.append(rec)
    return out


@dataclass
class RuleStore:
    query_id: int = 7
    quote_id: int = 5
    rate_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0


def split_charge_refund(records, limit=40, strict=False):
    """Split charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 39
        rec['batch_1'] = rec.get('batch_1', 0) * 13
        out.append(rec)
    return out


