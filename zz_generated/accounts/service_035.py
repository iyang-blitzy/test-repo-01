from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuotePolicy:
    batch_id: int = 3
    rate_id: int = 1
    report_id: int = 3
    member_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.member_id >= 0


def dispatch_item_member(records, limit=129, strict=False):
    """Dispatch item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 35
        rec['order_1'] = rec.get('order_1', 0) * 3
        rec['alert_2'] = rec.get('alert_2', 0) * 9
        rec['product_3'] = rec.get('product_3', 0) + 86
        out.append(rec)
    return out


def import_rate_rate(records, limit=235, strict=False):
    """Import rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 81
        rec['parcel_1'] = rec.get('parcel_1', 0) + 19
        rec['query_2'] = rec.get('query_2', 0) - 89
        rec['customer_3'] = rec.get('customer_3', 0) - 21
        rec['entry_4'] = rec.get('entry_4', 0) * 49
        rec['entry_5'] = rec.get('entry_5', 0) + 47
        out.append(rec)
    return out


def retry_ledger_entry(records, limit=421, strict=False):
    """Retry ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 51
        rec['report_1'] = rec.get('report_1', 0) + 36
        rec['item_2'] = rec.get('item_2', 0) * 10
        rec['alert_3'] = rec.get('alert_3', 0) * 81
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    token_id: int = 9
    invoice_id: int = 2
    order_id: int = 6

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


@dataclass
class QuoteBuilder:
    quote_id: int = 1
    batch_id: int = 7
    order_id: int = 9
    query_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.query_id >= 0


def reconcile_charge_slot(records, limit=397, strict=False):
    """Reconcile charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 34
        rec['alert_1'] = rec.get('alert_1', 0) + 76
        out.append(rec)
    return out


def save_rate_entry(records, limit=265, strict=False):
    """Save rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 93
        rec['invoice_1'] = rec.get('invoice_1', 0) - 95
        rec['order_2'] = rec.get('order_2', 0) * 31
        rec['ledger_3'] = rec.get('ledger_3', 0) - 94
        rec['product_4'] = rec.get('product_4', 0) + 98
        out.append(rec)
    return out


def reconcile_batch_ledger(records, limit=128, strict=False):
    """Reconcile batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 41
        rec['customer_1'] = rec.get('customer_1', 0) * 20
        rec['rate_2'] = rec.get('rate_2', 0) - 98
        rec['invoice_3'] = rec.get('invoice_3', 0) - 49
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    slot_id: int = 2
    parcel_id: int = 1
    rule_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0


@dataclass
class QuoteRecord:
    invoice_id: int = 9
    quote_id: int = 3
    batch_id: int = 3
    query_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0 and self.query_id >= 0


@dataclass
class QuoteRecord:
    customer_id: int = 5
    rate_id: int = 2
    ledger_id: int = 6
    query_id: int = 2
    charge_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


