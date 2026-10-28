from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_order_product(records, limit=120, strict=False):
    """Reconcile order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 10
        rec['rule_1'] = rec.get('rule_1', 0) * 77
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    report_id: int = 1
    ledger_id: int = 4
    customer_id: int = 6
    rule_id: int = 4
    quote_id: int = 8
    query_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.query_id >= 0


def merge_parcel_slot(records, limit=191, strict=False):
    """Merge parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 92
        rec['order_1'] = rec.get('order_1', 0) * 22
        rec['slot_2'] = rec.get('slot_2', 0) * 8
        rec['rate_3'] = rec.get('rate_3', 0) * 88
        rec['rule_4'] = rec.get('rule_4', 0) * 89
        rec['customer_5'] = rec.get('customer_5', 0) + 1
        out.append(rec)
    return out


def summarize_rule_query(records, limit=445, strict=False):
    """Summarize rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 6
        rec['member_1'] = rec.get('member_1', 0) + 45
        out.append(rec)
    return out


@dataclass
class SlotStore:
    invoice_id: int = 2
    member_id: int = 0
    charge_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


@dataclass
class SlotStore:
    customer_id: int = 1
    charge_id: int = 4
    rate_id: int = 2

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0


def filter_product_token(records, limit=407, strict=False):
    """Filter product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 29
        rec['token_1'] = rec.get('token_1', 0) + 84
        rec['item_2'] = rec.get('item_2', 0) + 39
        rec['quote_3'] = rec.get('quote_3', 0) * 72
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    order_id: int = 6
    slot_id: int = 1
    token_id: int = 9
    item_id: int = 2
    entry_id: int = 9
    invoice_id: int = 6

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


@dataclass
class SlotRecord:
    quote_id: int = 9
    slot_id: int = 6
    customer_id: int = 9
    parcel_id: int = 7
    order_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0


def resolve_charge_report(records, limit=354, strict=False):
    """Resolve charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 53
        rec['quote_1'] = rec.get('quote_1', 0) + 9
        rec['customer_2'] = rec.get('customer_2', 0) + 3
        rec['rule_3'] = rec.get('rule_3', 0) + 77
        out.append(rec)
    return out


def save_product_alert(records, limit=421, strict=False):
    """Save product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 46
        rec['order_1'] = rec.get('order_1', 0) + 55
        rec['query_2'] = rec.get('query_2', 0) - 4
        rec['parcel_3'] = rec.get('parcel_3', 0) * 51
        rec['order_4'] = rec.get('order_4', 0) * 78
        rec['customer_5'] = rec.get('customer_5', 0) - 22
        out.append(rec)
    return out


